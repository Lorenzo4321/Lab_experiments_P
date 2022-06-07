# External packages
import time
import os
import pygame
import random
import pandas as pd
import tkinter as tk
from tkinter import messagebox
import multiprocessing
import nidaqmx
from nidaqmx import constants
from nidaqmx.constants import TerminalConfiguration, AcquisitionType
from sys import exit
import socket
import pylsl
import numpy as np
from GUI2 import App, name, number
import itertools
import subprocess

# import psychopy


# Choose the computer
at_lab = True
EEG_pc = True

# Choose if using force or not
Only_visual = False
# Choose if using force or not
Ni_card = True

# Choose the modality
Fix_cond_block = False  # True = condition blocked in each block; False = condition randomized in each block
Practice_mood = False  # False = Skip the practice
Instructions = False  # False = skip the instructions
Order_exp = 2  # if Order = 1 -> first full, second empty; if Order = 2 -> first empty, second full

# Screen
Full_screen = True
WIDTH = 1400
HEIGHT = 700
size = WIDTH, HEIGHT

# Paths programs needed
if at_lab is True and EEG_pc is True:
    LabRecorder_path = r"c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\scripts\Exp_codes\LabRec\LabRecorder_Disp2_Tests.lnk"
    Keyboard_path = r"c:\Users\Disply2\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    EEG_module_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    impedence_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_local = r"c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2\Tests\CSV\\"
    csv_output_DataAyelet = r"r:\Experiments\TIMECODE_WP1p3\Force_Experiments_P\data\Data_Display2\HBFS\CSV\\"
elif at_lab is True and EEG_pc is False:
    LabRecorder_path = r"c:\...\Force_experiments_P\scripts\Exp_codes\LabRec\LabRecorder_Tests.lnk"
    Keyboard_path = r"D:\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_local = r"C:\Users\lorenzog\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"
else:
    LabRecorder_path = r"c:\...\Force_experiments_P\scripts\Exp_codes\LabRec\LabRecorder_Tests.lnk"
    csv_output_local = r"c:\Users\loren\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"

# Stimuli parameters
# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (69, 229, 33)
GREY = (167, 167, 167)
DARK_GREY = (105, 105, 105)
DARK_DARK_GREY = (101, 101, 101)
DARK_DARK_DARK_GREY = (130, 130, 130)
LIGHT_BLUE = (0, 255, 255)
# Position
stim_color = BLACK
Screen_Col = DARK_DARK_GREY
Screen_Col_response_window = DARK_DARK_DARK_GREY
stim_circle_size = 30
stim_square_size = stim_circle_size * 2
stim_triangle_size = stim_circle_size * 2
fixation_size = 3
fixation_color = RED  # color of fixation point.
Center = [(200, 425), (250, 425), (250, 375), (200, 375)]

# experiment variables:
# Stimuli parameters
Stimulus_length = 0.1
fixation_time = 1  # amount of time the fixation point is displayed
After_fixation_time = 1  # period of time between the fixation point and the first circle
inter_trial_delay = 0.7  # delay between end of trial and fixation of the next trial.
# response_time = 2
after_response_time = 3
# IMPORTANT! Activate the local clock
Exp_start_time = pylsl.local_clock()

# Choose the composition of your experiment
# foreperiod
foreperiods = [1, 2, 3]
nr_foreperiods_block = 1  # nr trials each block
nr_blocks = 1  # nr blocks (separated by breaks)
# force
force_level = [2, 3]
force_range = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
time_in_range = 0.2

# force calibration
force_calibration_bar_width = 500  # Do not change.
force_calibration_green_time = 30  # time (NOT in sec) you have to stay on the green area
force_calibration_green_width = 0.3  # Green area range in Voltage (2 for example means +-2V arround the center, so 4 voltage range)
force_calibration_green_center = force_level[0]  # In voltage (5 is 5V and its the center of the bar)
force_calibration_reset_time = 5  # time (NOT in sec) beeing outside the green area, afterwhich the count restarts
force_calibration_trial_number = 1  # amount of trials afterwhich a calibration is done
force_calibration_delay = 200  # How much delay between the trial end and the force calibration appears.



# Choose the jitter between the fization and the stimulus start
jit_low = 1.3
jit_high = 1.4
foreperiods_pool = np.zeros((nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))

force_pool = np.zeros((nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))
Pre_stim_ITI = np.random.uniform(jit_low, jit_high, nr_blocks * len(np.repeat(foreperiods, nr_foreperiods_block)))
Pre_stim_ITI = np.resize(Pre_stim_ITI, (nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))

if Fix_cond_block is True:
    for i in range(nr_blocks):
        random.shuffle(foreperiods)
        foreperiods_pool[i, :] = np.repeat(foreperiods, nr_foreperiods_block)
else:
       for i in  range(nr_blocks):
           For_block = np.repeat(foreperiods, nr_foreperiods_block)
           # force_rep = np.repeat(force_level, nr_foreperiods_block/2)
           random.shuffle(foreperiods)
           foreperiods_pool[i, :] = np.repeat(foreperiods, nr_foreperiods_block)
           # Force_block = np.resize(force_rep, len(For_block))
           # Cond_block = np.vstack((For_block, Force_block))
           # np.random.shuffle(np.transpose(Cond_block))
           # foreperiods_pool = Cond_block[0, :]
           # force_pool[i, :] = Cond_block[1, :]

if not Only_visual:
    def Ni_data_collection(between_process_force_list):
        '''
        Acquisition of the NI card signal
        :param between_process_force_list:
        :return:
        '''

        # Defining stream info:
        name_stream = 'Force'
        ID = '01A04310'  # 01A04310
        channels = 1
        sample_rate = 500
        datatype = 'double64'  # double64
        streamType = 'EEG'

        info_force = pylsl.stream_info(name_stream, streamType, channels, sample_rate, datatype, ID)
        force_outlet = pylsl.stream_outlet(info_force)

        with nidaqmx.Task() as task:
            task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
            task.timing.cfg_samp_clk_timing(rate=sample_rate, sample_mode=constants.AcquisitionType.CONTINUOUS)
            # , terminal_config = TerminalConfiguration.RSE
            while True:
                between_process_force_list.append(task.read())
                sample = pylsl.vectorf([task.read()])
                timestamps = pylsl.local_clock()
                # force_outlet.push_chunk(sample, timestamps)
                force_outlet.push_sample(sample, timestamps)


    # def create_calibration_pool():
    #     calibrations_pool = calibrations * nr_of_calibration_per_trial_num
    #     random.shuffle(calibrations_pool)
    #     return calibrations_pool

else:
    def fake_data(between_process_force_list):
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
        fake_force = 2  # itertools.count(start=0, step=1)
        while True:
            between_process_force_list.append(fake_force)

    # def create_calibration_pool():
    #     calibrations_pool = calibrations * nr_of_calibration_per_trial_num
    #     random.shuffle(calibrations_pool)
    #     return calibrations_pool


class Motor_reproduction_task(object):

    def __init__(self):
        pygame.init()
        # screen parameters
        if Full_screen is False:
            self.screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.screen = pygame.display.set_mode(size, pygame.FULLSCREEN)

        self.font = pygame.font.SysFont("Arial", 30)
        self.colors = {'Blue': BLUE, "Red": RED}
        self.trial_info = []
        self.trial_count = 1
        self.total_trial_num = 0
        self.current_stimuli_number = 1
        self.cur_key = ''
        self.trigg_outlet = ''

        # experiments parameters
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx
        self.screen_centerx = self.screen.get_rect().centerx
        # CSV file
        self.CSV_df_local = pd.DataFrame(
            columns=['Practice', 'Condition', 'Trial_start', 'Foreperiod', 'Catch', 'Fix_start', 'Fix_end',
                     'stim1_ons', 'stim1_offs', 'stim2_ons', 'stim2_offs', 'Key_press_start', 'Key_press_end',
                     'Trial_end'])

    def display_text_on_screen(self, text_str='', text_str_2='', text_str_3='', text_str_4='', text_str_5=''):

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
        textrect.centery = self.screen.get_rect().centery + 40
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_3, True, WHITE)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 80
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_4, True, WHITE)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 120
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_5, True, WHITE)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 200
        self.screen.blit(text, textrect)

        pygame.display.flip()

    def Exp1_intro(self):
        self.display_text_on_screen(text_str='Hello and welcome to our experiment!!!',
                                    text_str_3='To continue, press SPACE')
        self.wait_for_press()

    '''
    def Exp2_intro(self):

        self.display_text_on_screen(text_str='And now we will start with experiment 2!',
                                    text_str_3='To continue, press SPACE')
        self.wait_for_press()
'''

    def ExpFull_instruction(self, Pr):

        self.display_text_on_screen(
            text_str='In this part you will see two dot appearing on the screen, separated by a certain amount of time',
            text_str_2='The two dots will always appear in the center of the screen',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='After the second dot has disappeared, you will have a certain amount of time to make your response',
            text_str_2='What you must do is to REPRODUCE THE TIME PERIOD BETWEEN THE TWO BLACK DOTS',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='HOW TO DO THAT: press the sensor for the same amount of time you think the interval between the two dots was',
            text_str_2='You must start to press ONLY AFTER the second dot has disappeared',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='The beginning of each trial will be represented by a red dot sign appearing on the screen',
            text_str_2='Remember that you must REPRODUCE ONLY THE LENGTH BETWEEN THE TWO BLACK DOTS',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

        if Pr == 1:
            self.display_text_on_screen(text_str='We will start with a small practice',
                                        text_st_2='In this part you will receive feedback on your performance',
                                        text_str_5='To continue, press SPACE')
            self.wait_for_press()

    def ExpEmpty_instruction(self, Pr):

        self.display_text_on_screen(
            text_str='In this part you will see two dot appearing on the screen, separated by a certain amount of time',
            text_str_2='The two dots will always appear in the center of the screen',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='After the second dot has disappeared, you will have a certain amount of time to make your response',
            text_str_2='What you must do is to REPRODUCE THE TIME PERIOD BETWEEN THE TWO BLACK DOTS',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='HOW TO DO THAT: after the second dot has disappeared, wait for the same amount of time ',
            text_str_2='you think the interval between the two dots was',
            text_str_3='IMPORTANT: in this case the pressure on the sensor must not a continuos pressing, as before',
            text_str_4='You only need to press the sensor as you were pressing a key',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='The beginning of each trial will be represented by a red dot sign appearing on the screen',
            text_str_2='Remember that you must REPRODUCE ONLY THE LENGTH OF THE BLACK DOT',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

        if Pr == 1:
            self.display_text_on_screen(text_str='We will start with a small practice',
                                        text_st_2='In this part you will receive feedback on your performance',
                                        text_str_5='To continue, press SPACE')
            self.wait_for_press()

    def Exp_start(self):

        self.display_text_on_screen(text_str='Are you ready?',
                                    text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def Does_he_want_out(self):
        '''
        Checks last pygame events to see if ESCAPE button was presses.
        if so, moves to the exit screen.
        '''
        pygame.event.clear()
        for event in pygame.event.get():
            if event.key == pygame.K_ESCAPE:
                self.cur_key = "ESC"
                # close the process
                Ni_collect_process.close()
                # close the stream
                time.sleep(5)
                s.sendall(b"stop\n")
                # close the stream
                self.nidaqmx.Task.close()
                os.system("taskkill /f /im LabRecorder.exe")
                os.system("taskkill /f /im Keyboard.exe")
                # create CSV
                name, number = str(name[0]), str(number[0])
                # Experiment.CSV_df.to_csv(csv_output_path + name + '_' + number + '.csv', index=False)
                Experiment.CSV_df_local.to_csv(csv_output_local + name + '_' + number + '.csv',
                                               index=False)
                Experiment.CSV_df_local.to_csv(csv_output_DataAyelet + name + '_' + number + '.csv',
                                               index=False)
                # Quit the screen
                pygame.display.quit()
                pygame.quit()
                exit()

    def wait_for_press(self):
        '''
        Wait until a key is pressed
        '''
        pygame.event.clear()
        continue_flag = True
        while continue_flag:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.cur_key = "SPACE"
                        continue_flag = False
                        pygame.event.clear()
                        break

                    if event.key == pygame.K_ESCAPE:
                        self.cur_key = "ESC"
                        # self.Close_steps()
                        # close the process
                        Ni_collect_process.close()
                        # close the stream
                        s.sendall(b"stop\n")
                        # create CSV
                        name, number = str(name[0]), str(number[0])
                        Experiment.CSV_df_local.to_csv(csv_output_local + name + '_' + number + '.csv',
                                                       index=False)
                        Experiment.CSV_df_local.to_csv(csv_output_DataAyelet + name + '_' + number + '.csv',
                                                       index=False)
                        continue_flag = False
                        pygame.event.clear()
                        # quit the screen
                        pygame.display.quit()
                        pygame.quit()
                        os.system("taskkill /f /im LabRecorder.exe")
                        os.system("taskkill /f /im Keyboard.exe")
                        quit()
                        exit()
        return self.cur_key

    def Fixation_display(self, color=fixation_color, size=fixation_size):
        '''
        Displays a fixation dot.
        :param color: tuple, color (default defined in the beggining of the code)
        :param size: int, size (default defined in the beggining of the code)
        :param time: int, time of display (default defined in the beggining of the code).
        :return:
        '''
        pygame.event.clear()
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        self.CSV_df_local.loc[self.total_trial_num, 'Fix_start'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['fix_start'])
        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery), size)
        pygame.display.flip()
        self.wait_code(fixation_time)
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        self.CSV_df_local.loc[self.total_trial_num, 'Fix_end'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['fix_end'])

    def stimuli_display(self, stim_nr, color=stim_color):
        '''
        Displays the stimuli on screen.
        :param color: tuple, color of stimuli
        :return:
        '''
        # Display the stimuli for period of time
        pygame.event.clear()
        if stim_nr == 1:
            self.CSV_df_local.loc[self.total_trial_num, 'stim1_ons'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim1_ons'])
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'stim2_ons'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim2_ons'])

        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                           stim_circle_size)
        pygame.display.flip()
        self.wait_code(Stimulus_length)
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        if stim_nr == 1:
            self.CSV_df_local.loc[self.total_trial_num, 'stim1_offs'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim1_offs'])
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'stim2_offs'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim2_offs'])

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
            force = between_process_force_list[-1]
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

    def wait_code(self, wait_period):

        timeout_end = pylsl.local_clock() + wait_period
        while pylsl.local_clock() < timeout_end:
            if pylsl.local_clock() > timeout_end:
                break

    # def response_display(self, trial_SOA, add_response_time = response_time):
    #     '''
    #     Displays the stimuli on screen.
    #     :param color: tuple, color of stimuli
    #     :return:
    #     '''
    #     pygame.event.clear()
    #     self.screen.fill(Screen_Col)
    #     self.wait_code(trial_SOA + add_response_time)
    #     self.CSV_df_local.loc[self.total_trial_num, 'wind_end'] = pylsl.local_clock()
    #     self.screen.fill(Screen_Col)
    #     pygame.display.flip()

    def run_trial(self, Foreperiod, PreStim, Pr, Exp):

        #  Main function collecting all the other functions useful for a trial
        self.Does_he_want_out()  # checks if ESCAPE was pressed
        self.total_trial_num = self.total_trial_num + 1
        if Pr == 0:
            self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(0)
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(1)

        if Order_exp == 1:
            if Exp == 0:
                self.CSV_df_local.loc[self.total_trial_num, 'Condition'] = 'Full rep'
            else:
                self.CSV_df_local.loc[self.total_trial_num, 'Condition'] = 'Empty rep'
        else:
            if Exp == 0:
                self.CSV_df_local.loc[self.total_trial_num, 'Condition'] = 'Empty rep'
            else:
                self.CSV_df_local.loc[self.total_trial_num, 'Condition'] = 'Full rep'

        self.CSV_df_local.loc[self.total_trial_num, 'Foreperiod'] = str(Foreperiod)
        self.CSV_df_local.loc[self.total_trial_num, 'Trial_start'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['trial_start'])
        # Inter trial delay
        self.wait_code(inter_trial_delay)
        # Inter trial delay
        self.wait_code(inter_trial_delay)
        # Fixation display
        self.Fixation_display()
        # Fix to stim delay
        self.wait_code(PreStim)
        self.stimuli_display(1)
        self.wait_code(trial_SOA)
        self.stimuli_display(2)
        # Force calibration
        self.force_calibration()
        # response window
        self.wait_code(trial_SOA)
        # self.response_display(trial_SOA)
        # after response window
        self.wait_code(after_response_time)
        self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['trial_end'])


if __name__ == '__main__':

    ''' 
    @@@@@@@@@@@@@@@@@@@@@@@@
    EXPERIMENT START
    @@@@@@@@@@@@@@@@@@@@@@@@
    '''
    # Defining markers stream info:
    name_stream = 'My_Markers'
    ID = '1367D1'
    channels = 1
    sample_rate = 0
    datatype = 'string'
    streamType = 'Markers'

    trigg_info = pylsl.stream_info(name_stream, streamType, channels, sample_rate, datatype, ID)
    trigg_outlet = pylsl.stream_outlet(trigg_info)

    ''' RECORDING PROCEDURE'''
    mgr = multiprocessing.Manager()
    between_process_force_list = mgr.list()

    if Only_visual:
        Ni_collect_process = multiprocessing.Process(target=fake_data, args=(between_process_force_list,))
    if not Only_visual:
        Ni_collect_process = multiprocessing.Process(target=Ni_data_collection, args=(between_process_force_list,))

        if EEG_pc is True:
            app = App(LabRecorder_path, Keyboard_path, EEG_module_path, impedence_path, Ni_collect_process)
        else:
            app = App(LabRecorder_path, Keyboard_path, "", "", "")

        app.root.mainloop()

        if app.Quit_var == 0:

            # message if EEG is not activated
            if app.EEG_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='No EEG Signal. \nWould you like to proceed?', )
                if result is False:
                    quit()

            if app.Ni_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='No Ni Card Signal. \nWould you like to proceed?', )
                if result is False:
                    quit()

            # message if LabRecorder not activated
            if app.LabRecorder_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='LabRecorder not active. \n Do you wish to proceed?', )
                if result is False:
                    quit()

            # message if Keyboard is not activated
            if app.Keyboard_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='Keyboard.exe is not active. \n Do you wish to proceed?', )
                if result is False:
                    quit()

        else:
            quit()

        # use the socket function to interact with the lsl
        s = socket.create_connection(("localhost", 22345))

    # s.sendall(b"filename {root:C:\\Users\Disply2\Documents\Experiments\Lorenzo_Exp\ButtonVsSensor\Data_Display2
    # \XDF_files\\} " b"{template:exp%n\\%p_block_%b.xdf} {run:} {participant:} {task:}\n") s.sendall(b"start\n")

    ''' 
    @@@@@@@@@@@@@@@@@@@@@@@@
    EXPERIMENT START
    @@@@@@@@@@@@@@@@@@@@@@@@
    '''

    Experiment = Motor_reproduction_task()
    pygame.mouse.set_visible(False)
    Experiment.trigg_outlet = trigg_outlet

    if Practice_mood is True:
        Practice = 1
    else:
        Practice = 0

    for Exp_nr in range(1):

        if Instructions is True:

            if Exp_nr == 0:
                Experiment.Exp1_intro()
                trigg_outlet.push_sample(['Exp1_instr'])
                # if Order_exp == 1:
                Experiment.ExpFull_instruction(Practice)
                # else:
                #      Experiment.ExpEmpty_instruction(Practice)
            else:
                Experiment.Exp2_intro()
                trigg_outlet.push_sample(['Exp2_instr'])
                # if Order_exp == 1:
                #    Experiment.ExpEmpty_instruction(Practice)
                # else:
                Experiment.ExpFull_instruction(Practice)

    Experiment.Exp_start()
    trigg_outlet.push_sample(['Exp1_start'])
    # if Exp_nr == 0:
    #    trigg_outlet.push_sample(['Exp1_start'])
    # else:
    #    trigg_outlet.push_sample(['Exp2_start'])

    for Active_Block in range(len(foreperiods_pool)):
        for Active_trial in range(len(foreperiods_pool[0])):
            trial_SOA = foreperiods_pool[Active_Block, Active_trial]
            Trial_PreStim = Pre_stim_ITI[Active_Block, Active_trial]
            Experiment.run_trial(trial_SOA, Trial_PreStim, Practice, Exp_nr)
        if Active_Block == len(foreperiods_pool) - 1:

            # if Exp_nr == 0:
            trigg_outlet.push_sample(['Exp_end'])
            Experiment.display_text_on_screen(text_str='Good! You finished the experiment',
                                              text_str_2='to continue, Press SPACE key')
            Experiment.wait_for_press()
            # else:
            #    trigg_outlet.push_sample(['Exp2_end'])
            #    Experiment.display_text_on_screen(text_str='Good! You finished the experiment 2',
            #                                      text_str_2='to continue, Press SPACE key')
            #    Experiment.wait_for_press()
        else:
            Experiment.display_text_on_screen(text_str='Good! Take a break',
                                              text_str_2='to continue, Press SPACE key')
            Experiment.wait_for_press()

    Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                      text_str_2='To finish, Press SPACE key')
    Experiment.wait_for_press()

    time.sleep(3)

    # create CSV
    name, number = str(name[0]), str(number[0])
    Experiment.CSV_df_local.to_csv(csv_output_local + name + '_' + number + '.csv', index=False)
    # Experiment.CSV_df_local.to_csv(csv_output_DataAyelet + name + '_' + number + '.csv', index=False)
    # End of the experiment
    pygame.display.quit()
    pygame.quit()
    # close the stream
    if not Only_visual:
        # close the process
        Ni_collect_process.terminate()
        s.sendall(b"stop\n")
        os.system("taskkill /f /im LabRecorder.exe")
        if app.Keyboard_var != 0:
            os.system("taskkill /f /im Keyboard.exe")

    exit()
    quit()
