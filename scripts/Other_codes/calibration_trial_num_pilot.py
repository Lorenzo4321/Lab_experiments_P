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

at_lab = True  # When False, uses fake data for the force calibration
EEG_pc = True # When False, I'm using the normal pc

# Paths of other programs needed
if at_lab == True and EEG_pc == True:
    LabRecorder_path = r"c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\scripts\Exp_codes\LabRec\LabRecorder_Disp2_Tests.lnk"
    Keyboard_path = r"c:\Users\Disply2\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    EEG_module_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    impedence_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    # csv_output_local = r"c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2\Tests\CSV\\"
    # csv_output_DataAyelet = r"r:\Experiments\TIMECODE_WP1p3\Force_Experiments_P\data\Data_Display2\HBFS\CSV\\"
    csv_output_path = r"c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2\Tests\CSV\\"
#    LabRecorder_path = "D:\Lorenzo and Yoel\Recording Apps\LabRecorder\LabRecorder.exe"
#    EEG_module_path = "D:\Lorenzo and Yoel\Recording Apps\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
#    impedence_path = "D:\Lorenzo and Yoel\Recording Apps\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
#    csv_output_path = r"D:\Lorenzo and Yoel\ThePress_Mode\Data\CSV\\"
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
GREY = (127, 127, 127)
DARK_GREY = (105, 105, 105)
DARK_DARK_GREY = (101, 101, 101)
LIGHT_BLUE = (0, 255, 255)

# experiment variables (trial and timing)
Num_Of_Trials_Each_Period = 1  # Number of trials each foreperiod gets in each condition.
calibrations = [2, 4, 6]
nr_of_calibration_per_trial_num = 8
nr_of_trials = sum(calibrations*nr_of_calibration_per_trial_num)
nr_of_blocks = 1
nr_of_trials_per_block = nr_of_trials // nr_of_blocks
fore_periods = [600]  # Foreperiods possibilities
gap_time = 1500
conditions = ['HBFS']
ISI = 1.5  # first ISI\
stimuli_duration = 100  # Duration of display of stimuli (mseconds)
target_duration = 100  # Duration of display of target (mseconds)
response_window = 3500  # in the discrimination conditions, how long the response time window is.
Num_Of_Catch_Trials = 1  # number of catch trials per block
catch_trial_delay = 1700  # time until the end of the trial in catch trials

# Practice
# practice = False  # False == skip the practice
practice_length = 1  # Amount of trials per condition in practice.

# visuals. Play with these parameters to find the right combination
stim_color = BLACK
Screen_Col = DARK_DARK_GREY
Screen_Col_response_window = GREY
stim_circle_size = 50
fixation_size = 3
fixation_color = RED  # color of fixation point.
fixation_time = 1500  # amount of time the fixation point is displayed
inter_trial_delay = 1000  # delay between end of trial and fixation of the next trial.
delay_until_response_window = 1500

# force calibration
force_calibration_bar_width = 500  # Do not change.
force_calibration_green_time = 30  # time (NOT in sec) you have to stay on the green area
force_calibration_green_width = 0.5  # Green area range in Voltage (2 for example means +-2V arround the center, so 4 voltage range)
force_calibration_green_center = 1  # In voltage (5 is 5V and its the center of the bar)
force_calibration_reset_time = 5  # time (NOT in sec) beeing outside the green area, afterwhich the count restarts
force_calibration_trial_number = 1  # amount of trials afterwhich a calibration is done
force_calibration_delay = 200  # How much delay between the trial end and the force calibration appears.

# General Lists - Do not change.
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

def create_calibration_pool():
    calibrations_pool = calibrations * nr_of_calibration_per_trial_num
    random.shuffle(calibrations_pool)
    return calibrations_pool


''' EXPERIMENT!!!!'''
class SimpleDecisionTask(object):
    '''
    THE EXPERIMENT CLASS
    '''

    def __init__(self):
        # screen parameters
        pygame.init()
        self.gap_time = gap_time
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
        self.cur_block = 0
        self.calibration_count = -1
        self.count = 0

        # experiments parameters
        self.practice_length = practice_length
        self.practice_trial_number = 0
        self.First_ISI = ISI
        self.ISI = ISI - stimuli_duration
        self.delay_until_response_window = delay_until_response_window
        self.target_duration = target_duration
        self.stimuli_duration = stimuli_duration
        self.response_window = response_window
        self.constant_trials_per_condition = Num_Of_Trials_Each_Period + Num_Of_Catch_Trials
        self.trials_per_condition = Num_Of_Trials_Each_Period + Num_Of_Catch_Trials
        self.instruction_msg = "Press Space Key To Start"
        self.instruction_msg2 = 'press ESC to Exit at any time'

        self.CSV_df = pd.DataFrame(columns=['trial_start', 'practice', 'condition',
                                            'ISI4', 'fix_end', '1_start_time',
                                            '1_end_time',
                                            '2_start_time', '2_end_time',
                                            'foreperiod', 'trial_end',])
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

    def display_text_on_screen_practice(self):
        '''
        display the press sensor instruction during the response window for practice reasons
        '''
        self.screen.fill(Screen_Col_response_window)
        text = self.font.render('PRESS SENSOR NOW', True, RED)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 35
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

    def circle_stimuli_display(self, nr,color=stim_color):
        '''
        Displays a stimuli on screen.
        :param color: tuple, color of stimuli
        :return:
        '''
        # Display the stimuli for period of time
        self.CSV_df.loc[self.total_trial_num, str(nr) + '_start_time'] = self.time_stamp()
        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                           stim_circle_size)
        pygame.display.flip()
        self.trigg_outlet.push_sample(['circle_Show'])
        pygame.time.delay(self.stimuli_duration)
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        self.trigg_outlet.push_sample(['circle_end'])
        self.CSV_df.loc[self.total_trial_num, str(nr) + '_end_time'] = self.time_stamp()

    def target_display(self, target_type='circle', color=stim_color):
        '''
        Display a target on screen.
        Can display different target types: circle (default), square, triangle.
        :param target_type: str, square, triangle or circle
        :param color: tuple, target color
        :return:
        '''
        # Display the stimuli for period of time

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
        practice = True
        self.trigg_outlet.push_sample(['practice_start'])
        self.display_text_on_screen(text_str='We will now start with a short practice of the experiment.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()

        ### Practice first condition: single discrimination ###
        self.display_text_on_screen(
            text_str='In the experiment, you will see two dots apearing one after another',
            text_str_2='to continue, Press SPACE key',
            text_str_3='The dots will be seperated by a time gap.',)
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='After the two dots the screen color will slightly change.',
                                    text_str_3='This is your time to respond.',
                                    text_str_4='press the sensor for the same amount of time you think the gap between the dots was.',
                                    text_str_2='to continue, Press SPACE key')
        self.display_text_on_screen(
            text_str='Similar to the experiment itself, every random amount of trials you will have a force calibration',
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

            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 1, 'practice_HBFS',
                                                                           self.ISI]
            self.run_round_HBFS(practice=True)
            self.practice_trial_number += 1

        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.time.delay(500)
        self.display_text_on_screen(text_str='Great job!',
                                    text_str_2='to continue, Press SPACE key')
        self.display_text_on_screen(text_str='In the experiment ONLY THE SCREEN COLOR WILL CHANGE,',
                                    text_str_3='it WILL NOT be written on the screen to press the sensor.',
                                    text_str_4='press the sensor when the screen changes color.',
                                    text_str_2='to continue, Press SPACE key')
        pygame.time.delay(150)
        Experiment.wait_for_press()
        self.display_text_on_screen(text_str='Yoyu will now begin the experiment',
                                    text_str_3='',
                                    text_str_4='',
                                    text_str_2='press SPACE to start')


    def practice_calibration(self):
        '''
        Practice of the force calibration.
        The time needed to be spent on the green area is 3 times longer, to allow practice.
        :return:
        '''
        self.display_text_on_screen(text_str='Lets start by getting familiar with the force sensor.',
                                    text_str_3='On the screen you will see a bar representing the force you press.',
                                    text_str_4='During the experiment you need to press with force the green area',
                                    text_str_2='to continue, press SPACE key')
        self.wait_for_press()
        pygame.time.delay(200)
        self.display_text_on_screen(text_str='Play around with the force and when you are ready press SPACE',
                                    text_str_2='to continue, press SPACE key')
        self.wait_for_press()
        pygame.time.delay(200)
        Experiment.force_calibration(force_calibration_green_time)  # * 100
        self.display_text_on_screen(text_str='Great! Now we will begin with a calibration of force',
                                    text_str_2='to continue, press SPACE key')
        self.wait_for_press()
        pygame.time.delay(200)
        self.display_text_on_screen(text_str='Press the sensor until you are in the green area.',
                                    text_str_3='Try to stay as stable as you can whithin the green area.',
                                    text_str_4='After a set ammount of time in the green area, the screen will continue automaticly',
                                    text_str_2='to continue, press SPACE key')
        pygame.time.delay(200)
        self.wait_for_press()
        Experiment.force_calibration(force_calibration_green_time * 2)
        self.display_text_on_screen(text_str='This is the amount of force you need to press in the experiment',
                                    text_str_3='try to be accurate and replicate this force every time you need to respond.',
                                    text_str_2='to continue, press SPACE key')
        pygame.time.delay(200)
        self.wait_for_press()
        self.display_text_on_screen(text_str= 'To help you press with the same force,',
                                    text_str_3='you will have a force calibration every few random trials during the experiment.',
                                    text_str_4='The calibration time will be shorter.',
                                    text_str_2='to continue, press SPACE key')
        pygame.time.delay(200)
        self.wait_for_press()

    ### all the functions for running a single round in each condition ###

    def run_round_HBFS(self, practice=False):
        pygame.time.delay(inter_trial_delay)
        self.current_stimuli_number = 1
        if practice == False:
            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 0, 'single',
                                                                          self.First_ISI]
        elif practice == True:
            self.CSV_df.loc[self.total_trial_num, 'trial_start':'ISI4'] = [self.time_stamp(), 1,
                                                                           'practice_HBFS',
                                                                           self.ISI]
        self.Fixation_display()
        self.Does_he_want_out()  # checks if ESCAPE was pressed

        # present target
        pygame.time.delay(500)
        self.circle_stimuli_display(1)
        pygame.time.delay(self.stimuli_duration)
        pygame.time.delay(self.gap_time)
        self.circle_stimuli_display(2)
        self.CSV_df.loc[self.total_trial_num, 'foreperiod'] = self.gap_time
        self.trials_per_condition -= 1
        pygame.event.clear()
        self.CSV_df.loc[self.total_trial_num, 'trial_end'] = self.time_stamp()
        pygame.time.delay(self.delay_until_response_window)
        self.trigg_outlet.push_sample(['response_window_start'])
        self.screen.fill(Screen_Col_response_window)
        pygame.display.flip()
        if practice == True:
            self.display_text_on_screen_practice()
        pygame.display.flip()
        pygame.time.delay(self.response_window)
        self.trigg_outlet.push_sample(['response_window_end'])
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.time.delay(200)
        pygame.event.clear()
        self.total_trial_num += 1
        self.CSV_df.loc[self.total_trial_num, 'trial_end'] = self.time_stamp()
        self.CSV_df.to_csv(csv_output_path + str(number[0]) + '_' + str(name[0]) + '.csv', index=False)
        self.count += 1

    def run_condition(self, nr_of_trials_untill_calibration):
        # start the rounds of the game
        self.trials_per_condition = self.constant_trials_per_condition
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.time.delay(200)
        pygame.event.clear()
        self.force_calibration()
        self.CSV_df.loc[self.total_trial_num, 'calibration'] = 1
        self.CSV_df.loc[self.total_trial_num, 'next calibration'] = nr_of_trials_untill_calibration

        for trial in range(nr_of_trials_untill_calibration):  # taking a break at half the block
            self.run_round_HBFS()
            if self.count == nr_of_trials_per_block and self.cur_block != 1:
                self.count = 0
                self.cur_block += 1
                pygame.time.delay(1000)
                self.trigg_outlet.push_sample(['break_start'])
                Experiment.display_text_on_screen(text_str='take a little break.',
                                                  text_str_3='You can relax your finger from the sensor.',
                                                  text_str_2='to continue, Press SPACE key')
                Experiment.wait_for_press()
                Experiment.display_text_on_screen(text_str='We will start with a force calibration',
                                                  text_str_2='to continue, Press SPACE key')
                pygame.time.delay(200)
                Experiment.wait_for_press()
                self.trigg_outlet.push_sample(['break_end'])
                self.screen.fill(Screen_Col)
                pygame.display.flip()
                pygame.time.delay(200)
                self.force_calibration()
            self.count += 1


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

    if at_lab == True:
        app = App(LabRecorder_path, '', EEG_module_path, impedence_path, Ni_collect_proccess)
    else:
        app = App(LabRecorder_path, '', '', Ni_collect_proccess)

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
    calibrations_pool = create_calibration_pool()
    Experiment = SimpleDecisionTask()
    Experiment.trigg_outlet = trigg_outlet
    pygame.mouse.set_visible(False)
    Experiment.start_instruction_screen()
    Experiment.practice_calibration()
    Experiment.practice()

    for nr_of_trials_until_calibration in calibrations_pool:
        pygame.time.delay(500)
        trigg_outlet.push_sample(['block_start'])
        Experiment.run_condition(nr_of_trials_until_calibration)
        pygame.time.delay(inter_trial_delay)
        # if Experiment.cur_block == nr_of_blocks//2 and Experiment.cur_block != 1:
        #     Experiment.display_text_on_screen(text_str='You have reached 50%',
        #                                       text_str_2='to continue, Press SPACE key')
        #     Experiment.count = 0
        #     Experiment.wait_for_press()
        trigg_outlet.push_sample(['block_end'])

    # create CSV
    Experiment.display_text_on_screen(text_str='Thanks for the participation', text_str_2='To finish, Press SPACE key')
    run_boy = False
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
