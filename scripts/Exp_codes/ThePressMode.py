import pygame
import random
from sys import exit
import pandas as pd
import tkinter as tk
from tkinter import messagebox
import datetime
import pylsl
import time
import multiprocessing
from multiprocessing import Manager
import nidaqmx
from nidaqmx.constants import TerminalConfiguration
from GUI2 import App, name, number

at_lab = False  # When False, uses fake data for the force calibration
EEG_pc = False # When False, I'm using the normal pc

# Paths of other programs needed
if at_lab == True and EEG_pc == True:
    LabRecorder_path = "D:\Lorenzo and Yoel\Recording Apps\LabRecorder\LabRecorder.exe"
    EEG_module_path = "D:\Lorenzo and Yoel\Recording Apps\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    impedence_path = "D:\Lorenzo and Yoel\Recording Apps\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_path = r"D:\Lorenzo and Yoel\ThePress_Mode\Data\CSV\\"
elif at_lab == True and EEG_pc == False:
    LabRecorder_path = "D:\LabRecorder\LabRecorder.exe"
    # EEG_module_path = "D:\Lorenzo and Yoel\Recording Apps\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    # impedence_path = "D:\Lorenzo and Yoel\Recording Apps\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    ## CSV python folder
    csv_output_path = r"C:\Users\lorenzog\Documents\PYTHON\ThePress_Mode\Data\CSV\\"
    csv_output_path = r"C:\Users\lorenzog\Documents\MATLAB\ThePress_Mode\Data\CSV\\"
    ## CSV matlab folder
else:
    LabRecorder_path = "C:\Program Files\JetBrains\PyCharm Community Edition 2020.1.1\LabStreamingLayer\LabRecorder\LabRecorder.exe"
    EEG_module_path = "C:\Program Files\JetBrains\PyCharm Community Edition 2020.1.1\LabStreamingLayer\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    impedence_path = "C:\Program Files\JetBrains\PyCharm Community Edition 2020.1.1\LabStreamingLayer\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_path = r"C:\Users\fire-\OneDrive - rus10\#LIFE\Landau Lab\Lorenzo Project\The Press Mode\CSV\\"

# Stimuli Palette
WIDTH = 1200
HEIGHT = 800
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (200, 200, 0)
GREEN = (69, 229, 33)
GREY = (167, 167, 167)
DARK_GREY = (105, 105, 105)
DARK_DARK_GREY = (101, 101, 101)
LIGHT_BLUE = (0, 255, 255)

# experiment variables (trial and timing)
Num_Of_Trials_Each_Period = 1  # Number of trials each foreperiod gets in each condition.
fore_periods = [600]  # Foreperiods possibilities
conditions = ['single_m', 'single_d', 'entrainment_m', 'entrainment_d']
ISI = 800  # first ISI
stimuli_duration = 100  # Duration of display of stimuli (mseconds)
target_duration = 100  # Duration of display of target (mseconds)
disc_response_delay = 1500
response_window = 1500  # in the discrimination conditions, how long the response time window is.
Num_Of_Catch_Trials = 1  # number of catch trials per block
catch_trial_delay = 1700  # time until the end of the trial in catch trials

# Practice
# practice = False  # False == skip the practice
practice_length = 1  # Amount of trials per condition in practice.

# visuals. Play with these parameters to find the right combination
stim_color = DARK_GREY
Screen_Col = DARK_DARK_GREY
stim_circle_size = 7
stim_square_size = stim_circle_size * 2
stim_triangle_size = stim_circle_size * 2
fixation_size = 3
fixation_color = RED  # color of fixation point.
fixation_time = 1500  # ammount of time the fixation point is displayed
inter_trial_delay = 1500  # delay between end of trial and fixation of the next trial.

# force calibration
force_calibration_bar_width = 500  # Do not change.
force_calibration_green_time = 10  # time (NOT in sec) you have to stay on the green area
force_calibration_green_width = 0.5  # Green area range in Voltage (2 for example means +-2V arround the center, so 4 voltage range)
force_calibration_green_center = 2  # In voltage (5 is 5V and its the center of the bar)
force_calibration_reset_time = 5  # time (NOT in sec) beeing outside the green area, afterwhich the count restarts
force_calibration_trial_number = 1  # amount of trials afterwhich a calibration is done
force_calibration_delay = 200  # How much delay between the trial end and the force calibration appears.

# General Lists - Do not change.
foreperiods_pool = []
Center = [(200, 425), (250, 425), (250, 375), (200, 375)]
trial_info = []
time_stamps_start = []
time_stamps_end = []
time_stamps_first_stimuli = []

def Ni_data_collection(between_proccess_force_list):
    '''
    A function to collect data from the NI card.
    This function is run as a seperate proccess via multiproccessing.
    The function takes data from the NI card and streams it to an LSL stream called 'force'.
    Also, it streams the data to a global list to be used by the main proccess of the code.
    :param between_proccess_force_list: int, data from the NI card, between proccesses global list.
    :return:
    '''
    i = 0
    streams = pylsl.resolve_stream()
    info = pylsl.stream_info('Force', 'Data', 1, 1000, 'float32')
    outlet = pylsl.stream_outlet(info)
    with nidaqmx.Task() as task:
        task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)

        while True:
            between_proccess_force_list.append(task.read())
            sample = pylsl.vectorf([task.read()])
            outlet.push_sample(sample)
           # time.sleep(0.01)

def fake_data(between_proccess_force_list):
    '''
    Fake data instead of NI card collection proccess.
    Allows to run the code witout the NI card.
    Fake_force = int, in voltage.
    :return:
    '''
    i = 0
    streams = pylsl.resolve_stream()
    info = pylsl.stream_info('Force', 'Data', 1, 1000, 'float32')
    outlet = pylsl.stream_outlet(info)
    fake_force = 2
    while True:
        between_proccess_force_list.append(fake_force)
        time.sleep(0.01)

def Create_Foreperiod_Pool(practice=False):
    '''
    Creates a pool of foreperiods randomly.
    The code uses the foreperiods from this list randomly.
    Adds catch trials as '1'
    :param practice: if True, creates a foreperiod pool fitting to practice length.
    :return:
    '''
    # Foreperiods in the experiment
    if practice == False:
        for i in fore_periods:
            for j in range(Num_Of_Trials_Each_Period):
                foreperiods_pool.append(i)
        # Add Catch trials
        for i in range(Num_Of_Catch_Trials):
            foreperiods_pool.append(1)

    # Foreperiods in the practice
    else:
        for j in range(4):
            for i in range(practice_length - 1):
                if i % 2 == 0:
                    foreperiods_pool.append(800)
                else:
                    foreperiods_pool.append(600)
            random_catchtrial = random.randrange(len(foreperiods_pool) - practice_length, len(foreperiods_pool))
            foreperiods_pool.insert(random_catchtrial, 1)

def create_csv(info, start_times, end_times, onset_times, name, number):
    '''
    Creates a CSV file from data collected throughout the experiment.
    :param info: list, data from the experiment
    :param start_times: list, trial start timestapms.
    :param end_times: list, trial end timestamps
    :param onset_times: list, stimuli onset timestamps
    :param name: str, name of participant entered through GUI.
    :param number: str, number of participant entered through GUI.
    :return:
    '''
    output_CSV = pd.DataFrame(data=info, columns=['Num', 'Condition', 'Catch',
                                                  'ISI', 'Foreperiod'])
    output_CSV['Trial Start'] = start_times
    output_CSV['1st Simuli Onset'] = onset_times
    output_CSV['Trial End'] = end_times
    output_CSV.to_csv(csv_output_path + number + '_' + name + '.csv', index=False)

''' EXPERIMENT!!!!'''
class SimpleDecisionTask(object):
    '''
    THE EXPERIMENT CLASS
    '''

    def __init__(self):
        # screen parameters
        pygame.init()
        self.trigg_outlet = ''
        size = WIDTH, HEIGHT
        self.screen = pygame.display.set_mode(size, pygame.FULLSCREEN)
        self.font = pygame.font.SysFont("Arial", 30)
        self.colors = {'Blue': BLUE, "Red": RED}
        self.trial_info = []
        self.trial_count = 1
        self.total_trial_num = 0
        self.current_stimuli_number = 1
        self.start_time = 0
        self.cur_key = ''
        self.target_choices = ['square', 'triangle']
        self.square_or_triangle_target_stimulus = self.target_choices.pop(random.randrange(len(self.target_choices)))
        self.square_or_triangle_non_target_stimulus = self.target_choices[0]
        self.calibration_count = -1
        self.practice_foreperiod_pool = []

        # experiments parameters
        self.practice_length = practice_length
        self.practice_trial_number = 0
        self.First_ISI = ISI
        self.ISI = ISI - stimuli_duration
        self.disc_response_delay = disc_response_delay
        self.target_duration = target_duration
        self.stimuli_duration = stimuli_duration
        self.response_window = response_window
        self.constant_trials_per_condition = Num_Of_Trials_Each_Period + Num_Of_Catch_Trials
        self.trials_per_condition = Num_Of_Trials_Each_Period + Num_Of_Catch_Trials
        self.instruction_msg = "Press Space Key To Start"
        self.instruction_msg2 = 'press ESC to Exit at any time'

        self.CSV_df = pd.DataFrame(columns=['trial_start', 'practice', 'condition', 'press\passive',
                                            'ISI1', 'ISI2', 'ISI3', 'ISI4', 'catch', 'fix_end', '1_start_time',
                                            '1_end_time',
                                            '2_start_time', '2_end_time',
                                            '3_start_time', '3_end_time', 'foreperiod', 'target_start_time',
                                            'target_end_time', 'trial_end', 'target_type', 'response',
                                            'target_stimulus'])
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx

    def time_stamp(self):
        '''
        Creates current timestamp with milliseconds
        :return:
        '''
        curr_time_stamp = datetime.datetime.now() - self.start_time
        return curr_time_stamp.total_seconds()

    def display_text_on_screen(self, text_str, text_str_2='', text_str_3='', text_str_4=''):
        '''
        Display text on screen.
        NOTICE: text_str_2 is actually the bottom line, usually 'press SPACE to continue'.
        :param text_str: str, first line
        :param text_str_2: str, bottom line
        :param text_str_3: str, second line
        :param text_str_4: str, third line
        :return:
        '''
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        text = self.font.render(text_str, True, WHITE)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery

        self.screen.blit(text, textrect)
        text = self.font.render(text_str_2, True, WHITE)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 250

        self.screen.blit(text, textrect)
        text = self.font.render(text_str_3, True, WHITE)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 45
        self.screen.blit(text, textrect)
        text = self.font.render(text_str_4, True, WHITE)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 90
        self.screen.blit(text, textrect)
        pygame.display.flip()

    def Does_he_want_out(self):
        '''
        Checks last pygame events to see if ESCAPE button was presses.
        if so, moves to the exit screen.
        :return:
        '''
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN or event.type == pygame.KEYUP:
                if event.key == pygame.K_ESCAPE:
                    # Save the CSV file
                    # name, number = str(name[0]), str(number[0])
                    # Experiment.CSV_df.to_csv(csv_output_path + number + '_' + name + '.csv', index=False)
                    # Quit the screen
                    self.exit_screen()
                    quit()

    def start_instruction_screen(self):
        self.trigg_outlet.push_sample(['inst_start'])
        self.start_time = datetime.datetime.now()
        self.display_text_on_screen(self.instruction_msg, self.instruction_msg2)
        Experiment.wait_for_press()
        self.trigg_outlet.push_sample(['inst_end'])
        # pygame.time.delay(self.between_trials_time)

    def exit_screen(self):
        '''
        after ESCAPE is presses, shows this exit screen.
        :return:
        '''
        self.display_text_on_screen('to exit press ESCAPE', '')
        Experiment.wait_for_press()
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        self.CSV_df.to_csv(csv_output_path + str(number[0]) + '_' + str(name[0]) + '.csv', index=False)
        pygame.time.delay(1000)

    def stimuli_display(self, color=stim_color):
        '''
        Displays a stimuli on screen.
        :param color: tuple, color of stimuli
        :return:
        '''
        # Display the stimuli for period of time
        self.CSV_df.loc[self.total_trial_num, str(self.current_stimuli_number) + '_start_time'] = self.time_stamp()
        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                           stim_circle_size)
        pygame.display.flip()
        self.trigg_outlet.push_sample(['circle_Show'])
        pygame.time.delay(self.stimuli_duration)
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        self.trigg_outlet.push_sample(['circle_end'])
        self.CSV_df.loc[self.total_trial_num, str(self.current_stimuli_number) + '_end_time'] = self.time_stamp()

    def target_display(self, target_type='circle', color=stim_color):
        '''
        Display a target on screen.
        Can display different target types: circle (default), square, triangle.
        :param target_type: str, square, triangle or circle
        :param color: tuple, target color
        :return:
        '''
        # Display the stimuli for period of time
        if target_type == 'circle':
            self.CSV_df.loc[self.total_trial_num, 'target_type'] = target_type
            self.CSV_df.loc[self.total_trial_num, 'target_start_time'] = self.time_stamp()
            pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size)
            pygame.display.flip()
            self.trigg_outlet.push_sample(['target_cirlce_Show'])
            pygame.time.delay(self.target_duration)
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            self.CSV_df.loc[self.total_trial_num, 'target_end_time'] = self.time_stamp()
            self.trigg_outlet.push_sample(['target_circle_end'])

        elif target_type == 'square':
            self.CSV_df.loc[self.total_trial_num, 'target_type'] = target_type
            self.CSV_df.loc[self.total_trial_num, 'target_start_time'] = self.time_stamp()
            pygame.draw.rect(self.screen, color, [self.screen.get_rect().centerx - (stim_square_size / 2),
                                                  self.screen.get_rect().centery - (stim_square_size / 2),
                                                  stim_square_size, stim_square_size])
            pygame.display.flip()
            self.trigg_outlet.push_sample(['target_square_Show'])
            pygame.time.delay(self.target_duration + 50)
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            self.CSV_df.loc[self.total_trial_num, 'target_end_time'] = self.time_stamp()
            self.trigg_outlet.push_sample(['target_square_end'])

        elif target_type == 'triangle':
            self.CSV_df.loc[self.total_trial_num, 'target_type'] = target_type
            self.CSV_df.loc[self.total_trial_num, 'target_start_time'] = self.time_stamp()
            pygame.draw.polygon(self.screen, color, [
                (self.screen.get_rect().centerx, self.screen.get_rect().centery - stim_triangle_size / 2),
                (self.screen.get_rect().centerx - stim_triangle_size / 2,
                 self.screen.get_rect().centery + stim_triangle_size / 2),
                ((self.screen.get_rect().centerx + stim_triangle_size / 2,
                  self.screen.get_rect().centery + stim_triangle_size / 2))])
            pygame.display.flip()
            self.trigg_outlet.push_sample(['target_triangle_Show'])
            pygame.time.delay(self.target_duration)
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            self.CSV_df.loc[self.total_trial_num, 'target_end_time'] = self.time_stamp()
            self.trigg_outlet.push_sample(['target_triangle_end'])

    def Fixation_display(self, color=fixation_color, size=fixation_size):
        '''
        Displays a fixation dot.
        :param color: tuple, color (default defined in the beggining of the code)
        :param size: int, size (default defined in the beggining of the code)
        :param time: int, time of display (default defined in the beggining of the code).
        :return:
        '''
        self.Does_he_want_out()  # checks if ESCAPE was pressed

        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery), size)
        pygame.display.flip()
        self.trigg_outlet.push_sample(['fix_start'])
        pygame.time.delay(fixation_time)
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        self.trigg_outlet.push_sample(['fix_end'])
        self.CSV_df.loc[self.total_trial_num, 'fix_end'] = self.time_stamp()

    def wait_for_press(self):
        '''
        Waits for response from participant.
        ESCAPE will bring participant to the exit screen.
        SPACE will continue forward with the code.
        :return:
        '''
        pygame.event.clear()
        continue_flag = True
        while continue_flag:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        cur_key = "SPACE"
                        continue_flag = False
                        pygame.event.clear()
                        self.trigg_outlet.push_sample(['Key_space'])

                    if event.key == pygame.K_ESCAPE:
                        self.cur_key = "ESC"
                        pygame.display.quit()
                        pygame.quit()
                        exit()
                        continue_flag = False
                        pygame.event.clear()
        return self.cur_key


    def force_calibration(self, time_delay = force_calibration_green_time):
        '''
        Shows a force calibration bar.
        Recieves data from the NI_data_collection proccess.
        Runs on a continuos loop. Everytime the loop runs and the force is in the green area,
        adds 1 to a list. If the force is outside the greeen area - clears list.
        After a set ammout of repetitions (defined in time_delay) in which the force is in the green,
        continiues automatically to next line of code.
        :param time_delay: int, number of repetitions within green area. acts as a time delay.
        :return:
        '''
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.time.delay(500)
        pygame.event.clear()
        self.display_text_on_screen(text_str='Relax your finger.', text_str_2='')
        pygame.time.delay(2000)
        pygame.event.clear()
        green_top_border = self.screen_centery + 250 - (force_calibration_green_center*50) - (force_calibration_green_width*50)
        green_bottom_border = self.screen_centery + 250 - (force_calibration_green_center*50) + (force_calibration_green_width*50)
        continue_flag = True
        green_zone_counter = []
        non_green_zone_counter = []
        self.trigg_outlet.push_sample(['calibration_start'])
        while continue_flag:
            self.screen.fill(DARK_GREY)
            pygame.draw.rect(self.screen, (0,0,0), [self.screen.get_rect().centerx - 80,
                                                 self.screen.get_rect().centery - 255,
                                                 160, 510])
            pygame.draw.rect(self.screen, (243,188,61), [self.screen.get_rect().centerx - 75,
                                                  self.screen.get_rect().centery - 250,
                                                  150, 500])
            pygame.draw.rect(self.screen, (61,243,103), [self.screen.get_rect().centerx - 75,       # Draw Green Area
                                                   green_top_border,
                                                   150, force_calibration_green_width*100])
            force = between_proccess_force_list[-1]
            pygame.draw.line(self.screen, RED, (self.screen.get_rect().centerx - 75, self.screen_centery + 250  - (force*50)),
                             (self.screen.get_rect().centerx + 75, self.screen_centery + 250 - (force*50)), width = 2) ##change ot 250
            pygame.display.flip()
            pygame.time.delay(80)


            ###this system checks if the force was in the green zone for a period of time.
            if (self.screen_centery +250 - (force*50)) > green_top_border and (self.screen_centery +250 - (force*50)) < green_bottom_border:
                green_zone_counter.append(1)
                non_green_zone_counter = []
            else:
                non_green_zone_counter.append(1)
            ###if it was in the green zone for a while, break. if it got out of the green zone, restart green zone count
            if len(green_zone_counter) >= time_delay:
                self.trigg_outlet.push_sample(['calibration_end'])
                continue_flag = False
            if len(non_green_zone_counter) >= force_calibration_reset_time:
                green_zone_counter = []

            ### Exiting if keys are pressed
            event = pygame.event.get()
            if len(event) != 0:
                if event[-1].type == pygame.KEYDOWN or event[-1].type == pygame.KEYUP :
                    if event[-1].key == pygame.K_SPACE:
                        cur_key = "SPACE"
                        self.trigg_outlet.push_sample(['calibration_end'])
                        continue_flag = False
                    if event[-1].key == pygame.K_ESCAPE:
                        continue_flag = False
                        pygame.display.quit()
                        pygame.quit()
                        exit()


    def practice(self):
        '''
        The practice part of the code.
        The order of condition practiced is:
            1. single stimuli detection.
            2. 3 stimuli (entrainment) detection.
            3. single stimuli force response
            4. 3 stimuli (entrainment) force response.
        :return:
        '''
        Create_Foreperiod_Pool(practice=True)
        practice = True
        self.trigg_outlet.push_sample(['practice_start'])
        self.display_text_on_screen(text_str='We will now start with a short practice of the experiment.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='The experiment is divided into 4 conditions.',
                                    text_str_3='In all conditions you will see circles followed by a target: square or a triangle.',
                                    text_str_4='In some conditions the target shape has a meaning, in some it is meaningless.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='Before each condition you will have instructions, read them carefully.',
                                    text_str_3='They will say whether the target shape has meaning or not,',
                                    text_str_4='and what to do after the target is displayed.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='We will practice the first 2 conditions now.',
                                    text_str_3='In the following 2 conditions YOU NEED TO PAY ATTENTION TO SHAPE OF THE TARGET.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()

        ### Practice first condition: single discrimination ###
        self.display_text_on_screen(
            text_str='In this part, you will see a single circle followed by a target shape: triangle or square.',
            text_str_2='to continue, Press SPACE key',
            text_str_3='After each trial, report if you saw a ' + self.square_or_triangle_target_stimulus + ' by pressing harder.',
            text_str_4='If you saw a ' + self.square_or_triangle_non_target_stimulus + ' maintain the same force.')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='It can happen that no target will apear.',
                                    text_str_3='In this case, just continue pressing the same way we practiced.',
                                    text_str_2='to continue, Press SPACE key')
        self.display_text_on_screen(
            text_str='Similar to the experiment itself, every 2 trials you will have a force calibration',
            text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        pygame.event.clear()
        self.practice_trial_number = 0
        Experiment.force_calibration()
        for i in range(self.practice_length):
            if (self.practice_trial_number % force_calibration_trial_number) == 0 and self.practice_trial_number != 0:
                pygame.time.delay(150)
                self.force_calibration()
                self.practice_trial_number = 0

            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 1, 'practice_single_d',
                                                                           'practice_single_d', self.ISI,
                                                                           '',
                                                                           '',
                                                                           '']
            self.run_round_single_d(practice=True)
            self.practice_trial_number += 1

        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.time.delay(500)
        self.display_text_on_screen(text_str='Great job!',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()

        ### Practice second condition: entrainment discrimination ###
        self.display_text_on_screen(text_str='In this part you will do the same task with a small difference,',
                                    text_str_2='to continue, Press SPACE key',
                                    text_str_3='Intead of 1 circle, you will see 3 circles followed by a target: square or triangle')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(
            text_str='After each trial, report if you saw a ' + self.square_or_triangle_target_stimulus + ' by pressing harder.',
            text_str_3='If you saw a ' + self.square_or_triangle_non_target_stimulus + ' maintain the same force.',
            text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='It can happen that no target will apear.',
                                    text_str_3='In this case, just continue pressing the same way we practiced.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        pygame.time.delay(150)
        pygame.event.clear()
        self.practice_trial_number = 0
        Experiment.force_calibration()
        for i in range(self.practice_length):
            if (self.practice_trial_number % force_calibration_trial_number) == 0 and self.practice_trial_number != 0:
                self.force_calibration()
                self.practice_trial_number = 0

            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 1,
                                                                           'practice_entrainment_d',
                                                                           'practice_entrainment_d', self.ISI,
                                                                           self.ISI,
                                                                           self.ISI,
                                                                           self.ISI]
            Experiment.run_round_entrainment_d(practice=True)
            self.practice_trial_number += 1

        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.time.delay(500)
        self.display_text_on_screen(text_str='Wonderful!',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()

        ### Practice third condition: single motor ###
        self.display_text_on_screen(
            text_str='We will now practice the other 2 parts.',
            text_str_2='to continue, Press SPACE key',
            text_str_3='These parts are very different:',
            text_str_4='in these parts THE SHAPE HAS NO MEANING.')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(
            text_str='In this part you will see 1 circle followed by a target shape: square or triangle',
            text_str_2='to continue, Press SPACE key',
            text_str_3='in these parts THE SHAPE HAS NO MEANING.')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='After the target (whether triangle or square) shortly press harder.',
                                    text_str_3='Try to press as fast as possible after the target appears.',
                                    text_str_4='After a short press, return to the force we practiced in the calibration.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='It can happen that no target will apear.',
                                    text_str_3='In this case, just continue pressing the same way we practiced.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        pygame.event.clear()
        self.practice_trial_number = 0
        Experiment.force_calibration()
        for i in range(self.practice_length):
            if (self.practice_trial_number % force_calibration_trial_number) == 0 and self.practice_trial_number != 0:
                self.force_calibration()
                self.practice_trial_number = 0

            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 1, 'practice_single_m',
                                                                           'practice_single_m', self.First_ISI,
                                                                           '',
                                                                           '',
                                                                           '']
            Experiment.run_round_single_m(practice=True)
            self.practice_trial_number += 1

        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.time.delay(500)
        self.display_text_on_screen(text_str='Amazing! One last condition to practice.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(200)
        Experiment.wait_for_press()

        ### Practice fourth condition: entrainment motor ###
        self.display_text_on_screen(text_str='In this part you will do the same task with a small difference,',
                                    text_str_2='to continue, Press SPACE key',
                                    text_str_3='Intead of 1 circle, you will see 3 circles followed by a target: square or triangle')
        pygame.time.delay(200)
        Experiment.wait_for_press()
        self.display_text_on_screen(
            text_str='In this part you will see 3 circle followed by a target shape: square or triangle',
            text_str_2='to continue, Press SPACE key',
            text_str_3='in these parts THE SHAPE HAS NO MEANING.')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='After the target (whether triangle or square) shortly press harder.',
                                    text_str_3='Try to press as fast as possible after the target appears.',
                                    text_str_4='After a short press, return to the force we practiced in the calibration.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()

        self.display_text_on_screen(text_str='It can happen that no target will apear.',
                                    text_str_3='In this case, just continue pressing the same way we practiced.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        pygame.event.clear()
        self.practice_trial_number = 0
        Experiment.force_calibration()
        for i in range(self.practice_length):
            if (self.practice_trial_number % force_calibration_trial_number) == 0 and self.practice_trial_number != 0:
                self.force_calibration()
                self.practice_trial_number = 0

            Experiment.run_round_entrainment_m(practice=True)
            self.practice_trial_number += 1

        foreperiods_pool = []

        self.display_text_on_screen(text_str='Gret job! you have finished the practice.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='We will now begin with the experiment itself!',
                                    text_str_2='to start the experiment, press SPACE')
        self.wait_for_press()
        pygame.time.delay(150)
        pygame.event.clear()
        self.trigg_outlet.push_sample(['practice end'])

    def practice_calibration(self):
        '''
        Practice of the force calibration.
        The time needed to be spent on the green area is 3 times longer, to allow practice.
        :return:
        '''
        self.display_text_on_screen(text_str='We will begin with a short calibration of force',
                                    text_str_2='to continue, press SPACE key')
        self.wait_for_press()
        pygame.time.delay(200)
        self.display_text_on_screen(text_str='Press the sensor until you are in the green area.',
                                    text_str_3='Try to stay as stable as you can whithin the green area.',
                                    text_str_4='After a set ammount of time in the green area, the screen will continue automaticly',
                                    text_str_2='to continue, press SPACE key')
        pygame.time.delay(200)
        self.wait_for_press()
        Experiment.force_calibration(force_calibration_green_time * 3)
        self.display_text_on_screen(text_str='Try to keep the force as stable as you can throught the experiment.',
                                    text_str_2='to continue, press SPACE key')
        pygame.time.delay(200)
        self.wait_for_press()
        self.display_text_on_screen(text_str=(
            'To help you stay stable, you will have a force calibration every 2 trials during the experiment.'),
                                    text_str_3='The calibration time will be shorter.',
                                    text_str_2='to continue, press SPACE key')
        pygame.time.delay(200)
        self.wait_for_press()

    ### all the functions for running a single round in each condition ###

    def run_round_entrainment_d(self, practice=False):
        pygame.time.delay(inter_trial_delay)
        self.current_stimuli_number = 1
        if practice == False:
            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 0, 'entrainment','disc', self.First_ISI, self.ISI, self.ISI,self.ISI]
        elif practice == True:
            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 1,'practice_entrainment_d','practice_entrainment_d', self.ISI,self.ISI,self.ISI,self.ISI]

        self.Fixation_display()
        self.Does_he_want_out()  # checks if ESCAPE was pressed

        # present target
        pygame.time.delay(self.First_ISI)
        for i in range(3):
            self.stimuli_display()
            self.current_stimuli_number += 1
            self.Does_he_want_out()
            pygame.time.delay(self.ISI)
        foreperiod = foreperiods_pool.pop(random.randrange(len(foreperiods_pool)))
        shape = random.choice(['square', 'triangle'])

        if foreperiod != 1:
            self.CSV_df.loc[self.total_trial_num, 'foreperiod'] = foreperiod
            self.CSV_df.loc[self.total_trial_num, 'catch'] = '0'
            pygame.time.delay(foreperiod)
            self.target_display(shape)
            self.CSV_df.loc[self.total_trial_num, 'target_type'] = [shape]
        else:
            self.CSV_df.loc[self.total_trial_num, 'foreperiod'] = 0
            self.CSV_df.loc[self.total_trial_num, 'catch'] = '1'
            pygame.time.delay(catch_trial_delay)

        self.trials_per_condition -= 1
        pygame.event.clear()
        pygame.time.delay(self.disc_response_delay)
        self.trigg_outlet.push_sample(['response_window_start'])
        self.display_text_on_screen(text_str='if you saw a ' + self.square_or_triangle_target_stimulus +
                                             ' press harder now', text_str_2='')
        pygame.time.delay(self.response_window)
        self.trigg_outlet.push_sample(['response_window_end'])
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.time.delay(200)
        pygame.event.clear()
        self.total_trial_num += 1
        self.CSV_df.loc[self.total_trial_num, 'trial_end'] = self.time_stamp()
        self.CSV_df.to_csv(csv_output_path + str(number[0]) + '_' + str(name[0]) + '.csv', index=False)


    def run_round_entrainment_m(self, practice=False):
        pygame.time.delay(inter_trial_delay)
        self.current_stimuli_number = 1
        if practice == False:
            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 0, 'entrainment', 'motor', self.First_ISI, self.ISI, self.ISI,self.ISI]

        elif practice == True:
           self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 1, 'practice_entrainment_m', 'practice_entrainment_m', self.ISI, self.ISI, self.ISI,self.ISI]

        self.Fixation_display()
        self.Does_he_want_out()  # checks if ESCAPE was pressed

        # present target
        pygame.time.delay(self.First_ISI)
        for i in range(3):
            self.stimuli_display()
            self.current_stimuli_number += 1
            self.Does_he_want_out()
            pygame.time.delay(self.ISI)
        foreperiod = foreperiods_pool.pop(random.randrange(len(foreperiods_pool)))
        shape = random.choice(['square', 'triangle'])

        if foreperiod != 1:
            self.CSV_df.loc[self.total_trial_num, 'foreperiod'] = foreperiod
            self.CSV_df.loc[self.total_trial_num, 'catch'] = '0'
            pygame.time.delay(foreperiod)
            self.target_display(shape)
            self.trigg_outlet.push_sample(['response_window_start'])
            self.CSV_df.loc[self.total_trial_num, 'target_type'] = [shape]
            self.trials_per_condition -= 1
            self.CSV_df.loc[self.total_trial_num, 'trial_end'] = self.time_stamp()
            pygame.time.delay(self.response_window)
            self.trigg_outlet.push_sample(['response_window_end'])

        else:
            self.CSV_df.loc[self.total_trial_num, 'foreperiod'] = 0
            self.CSV_df.loc[self.total_trial_num, 'catch'] = '1'
            self.trigg_outlet.push_sample(['response_window_start'])
            pygame.time.delay(catch_trial_delay)
            self.trigg_outlet.push_sample(['response_window_end'])
            self.trials_per_condition -= 1
            pygame.event.clear()
            self.CSV_df.loc[self.total_trial_num, 'trial_end'] = self.time_stamp()
            self.total_trial_num += 1
        self.CSV_df.to_csv(csv_output_path + str(number[0]) + '_' + str(name[0]) + '.csv', index=False)

    def run_round_single_d(self, practice=False):
        pygame.time.delay(inter_trial_delay)
        self.current_stimuli_number = 1
        if practice == False:
            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 0, 'single',
                                                                           'disc', self.First_ISI, '',
                                                                           '',
                                                                           '']
        elif practice == True:
            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 1,
                                                                           'practice_single_d',
                                                                           'practice_single_d', self.ISI,
                                                                           '',
                                                                           '',
                                                                           '']
        self.Fixation_display()
        self.Does_he_want_out()  # checks if ESCAPE was pressed

        # present target
        pygame.time.delay(self.First_ISI)
        self.stimuli_display()
        pygame.time.delay(self.stimuli_duration)
        foreperiod = foreperiods_pool.pop(random.randrange(len(foreperiods_pool)))
        shape = random.choice(['square', 'triangle'])

        if foreperiod != 1:
            self.CSV_df.loc[self.total_trial_num, 'foreperiod'] = foreperiod
            self.CSV_df.loc[self.total_trial_num, 'catch'] = '0'
            pygame.time.delay(foreperiod)
            self.target_display(shape)
            self.CSV_df.loc[self.total_trial_num, 'target_type'] = [shape]


        else:
            self.CSV_df.loc[self.total_trial_num, 'foreperiod'] = 0
            self.CSV_df.loc[self.total_trial_num, 'catch'] = '1'
            pygame.time.delay(catch_trial_delay)

        self.trials_per_condition -= 1
        pygame.event.clear()
        self.CSV_df.loc[self.total_trial_num, 'trial_end'] = self.time_stamp()
        pygame.time.delay(self.disc_response_delay)
        self.trigg_outlet.push_sample(['response_window_start'])
        self.display_text_on_screen(text_str='if you saw a ' + self.square_or_triangle_target_stimulus +
                                             ' press harder', text_str_2='')
        pygame.time.delay(self.response_window)
        self.trigg_outlet.push_sample(['response_window_end'])
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.time.delay(200)
        pygame.event.clear()
        self.total_trial_num += 1
        self.CSV_df.loc[self.total_trial_num, 'trial_end'] = self.time_stamp()
        self.CSV_df.to_csv(csv_output_path + str(number[0]) + '_' + str(name[0]) + '.csv', index=False)

    def run_round_single_m(self, practice=False):
        pygame.time.delay(inter_trial_delay)
        self.current_stimuli_number = 1

        if practice == False:
            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 0, 'single','motor', self.First_ISI, '','','']
        elif practice == True:
            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 1, 'practice_single_m', 'practice_single_m', self.ISI, '', '', '']

        self.Fixation_display()
        self.Does_he_want_out()  # checks if ESCAPE was pressed

        # present target
        pygame.time.delay(self.First_ISI)
        self.stimuli_display()
        pygame.time.delay(self.stimuli_duration)
        foreperiod = foreperiods_pool.pop(random.randrange(len(foreperiods_pool)))
        shape = random.choice(['square', 'triangle'])

        if foreperiod != 1:
            self.CSV_df.loc[self.total_trial_num, 'foreperiod'] = foreperiod
            self.CSV_df.loc[self.total_trial_num, 'catch'] = '0'
            pygame.time.delay(foreperiod)
            self.target_display(shape)
            self.trigg_outlet.push_sample(['response_window_start'])
            self.CSV_df.loc[self.total_trial_num, 'target_type'] = [shape]
            self.trials_per_condition -= 1
            pygame.time.delay(self.response_window)
            self.trigg_outlet.push_sample(['response_window_end'])
            self.CSV_df.loc[self.total_trial_num, 'trial_end'] = self.time_stamp()

        else:
            self.CSV_df.loc[self.total_trial_num, 'foreperiod'] = 0
            self.CSV_df.loc[self.total_trial_num, 'catch'] = '1'
            self.trigg_outlet.push_sample(['response_window_start'])
            pygame.time.delay(catch_trial_delay)
            self.trigg_outlet.push_sample(['response_window_end'])
            self.trials_per_condition -= 1
            pygame.event.clear()
            self.CSV_df.loc[self.total_trial_num, 'trial_end'] = self.time_stamp()
            self.total_trial_num += 1

        self.CSV_df.to_csv(csv_output_path + str(number[0]) + '_' + str(name[0]) + '.csv', index=False)

    ####navigate run all conditions####
    def run_condition(self, curr_condition):
        '''
        Given a current condition, runs all the rounds of this condition.
        Each condition is divided into 2 blocks.
        the 4 conditions it can receive are:
            1. single detection = single_d
            2. entrainment detection = entrainment_d
            3. single motor response = single_m
            4. entrainment motor response = entrainment_m
        :param curr_condition: str, current condition.
        :return:
        '''
        # start the rounds of the game
        self.trials_per_condition = self.constant_trials_per_condition

        if curr_condition == 'single_m':
            self.display_text_on_screen(
                text_str='You will see a single circle followed by a target shape: a square or a triangle.',
                text_str_2='Press SPACE to continue',
                text_str_3='In this part, the target shape is not important.',
                text_str_4='Press after the target. it does not matter if it was  a triangle or a square')
            pygame.time.delay(150)
            self.wait_for_press()
            self.display_text_on_screen(text_str='We will begin with a short calibration of force',
                                        text_str_2='to continue, press SPACE key')
            pygame.time.delay(200)
            self.wait_for_press()

            self.screen.fill(Screen_Col)
            pygame.display.flip()
            pygame.time.delay(200)
            pygame.event.clear()
            count = 0
            block_length = len(foreperiods_pool)  # counting trials for breaks
            self.force_calibration()
            for trial in range(len(foreperiods_pool)):  # taking a break at half the block
                self.calibration_count += 1
                if count == (int(round(block_length / 2))):
                    pygame.time.delay(1000)
                    self.trigg_outlet.push_sample(['break_start'])
                    self.calibration_count = 0
                    Experiment.display_text_on_screen(text_str='take a little break.',
                                                      text_str_3='You can relax your finger from the sensor.',
                                                      text_str_2='to continue, Press SPACE key')
                    Experiment.wait_for_press()
                    Experiment.display_text_on_screen(text_str='We will start with a force calibration',
                                                      text_str_2='to continue, Press SPACE key')
                    pygame.time.delay(500)
                    Experiment.wait_for_press()
                    self.trigg_outlet.push_sample(['break_end'])
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
                    pygame.time.delay(500)
                    self.force_calibration()

                if self.calibration_count == force_calibration_trial_number:
                    pygame.time.delay(force_calibration_delay)
                    self.force_calibration()
                    self.calibration_count = 0

                self.run_round_single_m()
                count += 1
            self.calibration_count = 0

        elif curr_condition == 'single_d':
            self.display_text_on_screen(
                text_str='You will now see one circle followed by a square or a triangle. afterwhich there will be a short delay.',
                text_str_2='Press SPACE to continue',
                text_str_3='After each trial, report if you saw a ' + self.square_or_triangle_target_stimulus + ' by pressing harder.',
                text_str_4='If you saw a ' + self.square_or_triangle_non_target_stimulus + ' maintain the same force.')
            pygame.time.delay(150)
            self.wait_for_press()
            self.display_text_on_screen(text_str='We will begin with a short calibration of force',
                                        text_str_2='to continue, press SPACE key')
            pygame.time.delay(200)
            self.wait_for_press()
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            pygame.time.delay(200)
            pygame.event.clear()
            count = 0
            block_length = len(foreperiods_pool)  # counting trials for breaks
            self.force_calibration()
            for trial in range(len(foreperiods_pool)):  # taking a break at half the block
                self.calibration_count += 1
                if count == (int(round(block_length / 2))):
                    pygame.time.delay(1000)
                    self.trigg_outlet.push_sample(['break_start'])
                    self.calibration_count = 0
                    Experiment.display_text_on_screen(text_str='take a little break',
                                                      text_str_3='You can relax you finger from the sensor',
                                                      text_str_2='to continue, Press SPACE key')
                    Experiment.wait_for_press()
                    Experiment.display_text_on_screen(text_str='We will start with a force calibration',
                                                      text_str_2='to continue, Press SPACE key')
                    pygame.time.delay(500)
                    Experiment.wait_for_press()
                    self.trigg_outlet.push_sample(['break_end'])
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
                    pygame.time.delay(500)
                    self.force_calibration()
                if self.calibration_count == force_calibration_trial_number:
                    pygame.time.delay(force_calibration_delay)
                    self.force_calibration()
                    self.calibration_count = 0

                self.run_round_single_d()
                count += 1
            self.calibration_count = 0

        elif curr_condition == 'entrainment_m':
            self.display_text_on_screen(
                text_str='You will see a 3 circles followed by a target shape: a square or a triangle.',
                text_str_2='Press SPACE to continue',
                text_str_3='In this part, the target shape is not important.',
                text_str_4='Press after the target. it does not matter if it was  a triangle or a square')
            pygame.time.delay(150)
            Experiment.wait_for_press()
            self.display_text_on_screen(text_str='We will begin with a short calibration of force',
                                        text_str_2='to continue, press SPACE key')
            pygame.time.delay(200)
            self.wait_for_press()
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            pygame.time.delay(200)
            pygame.event.clear()
            count = 0
            block_length = len(foreperiods_pool)  # counting trials for breaks
            self.force_calibration()
            for trial in range(len(foreperiods_pool)):  # taking a break at half the block
                self.calibration_count += 1
                if count == (int(round(block_length / 2))):
                    pygame.time.delay(1000)
                    self.trigg_outlet.push_sample(['break_start'])
                    self.calibration_count = 0
                    Experiment.display_text_on_screen(text_str='take a little break',
                                                      text_str_3='You can relax you finger from the sensor',
                                                      text_str_2='to continue, Press SPACE key')
                    Experiment.wait_for_press()
                    Experiment.display_text_on_screen(text_str='We will start with a force calibration',
                                                      text_str_2='to continue, Press SPACE key')
                    pygame.time.delay(500)
                    Experiment.wait_for_press()
                    self.trigg_outlet.push_sample(['break_end'])
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
                    pygame.time.delay(500)
                    self.force_calibration()

                if self.calibration_count == force_calibration_trial_number:
                    pygame.time.delay(force_calibration_delay)
                    self.force_calibration()
                    self.calibration_count = 0

                self.run_round_entrainment_m()
                count += 1
            self.calibration_count = 0

        elif curr_condition == 'entrainment_d':
            self.display_text_on_screen(
                text_str='You will now see 3 circles followed by a square or a triangle. afterwhich there will be a short delay.',
                text_str_2='Press SPACE to continue',
                text_str_3='After each trial, report if you saw a ' + self.square_or_triangle_target_stimulus + ' by pressing harder.',
                text_str_4='If you saw a ' + self.square_or_triangle_non_target_stimulus + ' keep pressing with the same force.')
            pygame.time.delay(150)
            self.wait_for_press()
            self.display_text_on_screen(text_str='We will begin with a short calibration of force',
                                        text_str_2='to continue, press SPACE key')
            pygame.time.delay(200)
            self.wait_for_press()
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            pygame.time.delay(200)
            pygame.event.clear()
            count = 0
            block_length = len(foreperiods_pool)  # counting trials for breaks
            self.force_calibration()
            for trial in range(len(foreperiods_pool)):  # taking a break at half the block
                self.calibration_count += 1
                if count == (int(round(block_length / 2))):
                    pygame.time.delay(1000)
                    self.trigg_outlet.push_sample(['break_start'])
                    self.calibration_count = 0
                    Experiment.display_text_on_screen(text_str='take a little break',
                                                      text_str_3='You can relax you finger from the sensor',
                                                      text_str_2='to continue, Press SPACE key')
                    Experiment.wait_for_press()
                    Experiment.display_text_on_screen(text_str='We will start with a force calibration',
                                                      text_str_2='to continue, Press SPACE key')
                    pygame.time.delay(500)
                    Experiment.wait_for_press()
                    self.trigg_outlet.push_sample(['break_end'])
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
                    pygame.time.delay(500)
                    self.force_calibration()

                if self.calibration_count == force_calibration_trial_number:
                    pygame.time.delay(force_calibration_delay)
                    self.force_calibration()
                    self.calibration_count = 0

                self.run_round_entrainment_d()
                count += 1
            self.calibration_count = 0

if __name__ == '__main__':
    '''
    The main code of the experiment.
    Works according to this algorhythm:
        1. creating a between proccess list so information can run between the
        collection proccess and the main code.
        2. starts the background proccess of data collection from the NI card (NI_data_collection).
        3. opens an LSL stream for the markers.
        4. starts beggining GUI
        5. starts the experiment code.
        6. starts calibration practice
        7. starts conditions practice.
        8. runs all 4 blocks with 4 conditions.
        9. stops after 2 blocks for a "you have reached 50% message"
        10. final screen and creating output CSV file 
    '''

    ''' RECORDING PROCEDURE'''
    mgr = Manager()
    between_proccess_force_list = mgr.list()

    # built for Sweden
    if at_lab == True:
        Ni_collect_proccess = multiprocessing.Process(target=Ni_data_collection, args=(between_proccess_force_list,))
    else:
        Ni_collect_proccess = multiprocessing.Process(target=fake_data, args=(between_proccess_force_list,))

    trigg_info = pylsl.stream_info('Markers', 'Markers', 1, 0, 'string')
    trigg_outlet = pylsl.stream_outlet(trigg_info)

    if at_lab == True and EEG_pc == True:
        app = App(LabRecorder_path, EEG_module_path, impedence_path, Ni_collect_proccess)
    elif at_lab == True and EEG_pc == False:
        app = App(LabRecorder_path, "", "", Ni_collect_proccess)
    else:
        app = App(LabRecorder_path, EEG_module_path, impedence_path, Ni_collect_proccess)

    app.root.mainloop()
    # message if EEG is not activated
    if app.EEG_var == 0:
        root2 = tk.Tk()
        root2.withdraw()
        result = tk.messagebox.askokcancel(title=None,
                                           message='No EEG Signal. \nWould you like to procceed?', )
        if result == False:
            quit()

    if app.Ni_var == 0:
        root2 = tk.Tk()
        root2.withdraw()
        result = tk.messagebox.askokcancel(title=None,
                                           message='No Ni Card Signal. \nWould you like to procceed?', )
        if result == False:
            quit()

    # message if LabRecorder not activated
    if app.LabRecorder_var == 0:
        root2 = tk.Tk()
        root2.withdraw()
        result = tk.messagebox.askokcancel(title=None, message='LabRecorder not active. \n Do you wish to procceed?', )
        if result == False:
            quit()

    ''' EXPERIMENT START'''
    Experiment = SimpleDecisionTask()
    Experiment.trigg_outlet = trigg_outlet
    pygame.mouse.set_visible(False)
    Experiment.start_instruction_screen()
    #Experiment.practice_calibration()
    #Experiment.practice()
    cur_block = 0
    foreperiods_pool = []
    for i in range(len(conditions)):
        pygame.time.delay(500)
        Create_Foreperiod_Pool()
        cur_block += 1
        cur_condition = conditions.pop(random.randrange(len(conditions)))
        trigg_outlet.push_sample(['block_start'])
        Experiment.run_condition(cur_condition)
        pygame.time.delay(inter_trial_delay)
        if cur_block == 2:
            Experiment.display_text_on_screen(text_str='You have reached 50%',
                                              text_str_2='to continue, Press SPACE key')
            Experiment.wait_for_press()
        trigg_outlet.push_sample(['block_end'])

    # create CSV
    Experiment.display_text_on_screen(text_str='Thanks for the participation', text_str_2='To finish, Press SPACE key')
    run_boy = False
    Experiment.CSV_df['target_stimulus'] = Experiment.square_or_triangle_target_stimulus
    Experiment.wait_for_press()
    name, number = str(name[0]), str(number[0])
    Experiment.CSV_df.to_csv(csv_output_path + number + '_' + name + '.csv', index=False)

    # End of the experiment
    Ni_collect_proccess.close()
    pygame.display.quit()
    pygame.quit()
    exit()
    quit()

'''Close the streams at the end of the experiment'''

''' Close all the processes running in the background'''
