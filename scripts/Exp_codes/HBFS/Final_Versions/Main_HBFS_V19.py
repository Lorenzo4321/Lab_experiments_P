# External packages
import multiprocessing
import os
import random
import socket
import time
import tkinter as tk
from sys import exit
from tkinter import messagebox
import nidaqmx
import numpy
import numpy as np
import pandas as pd
import pygame
import pylsl
from nidaqmx.constants import TerminalConfiguration, AcquisitionType

at_lab = True
Display2_pc = True
EEG_laptop = True

# Paths programs needed
LabRecorder_path = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\scripts" \
                   r"\LabRec\LabRecorder_Disp2_HBFS.lnk"
Keyboard_path = r"c:\Users\owner\Documents\Experiments\labstreaminglayer_FINAL\Apps\Input-1.15.0-Win_amd64\Input\Keyboard.exe"
csv_output_local = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2" \
                   r"\HBFS\CSV\\"
csv_output_DataAyelet = r"r:\Experiments\TIMECODE_WP1p3\Datasets\HBFS\Main\CSV\\"

# Visualize only visual task and collect the markers
Only_visual = False

if Only_visual is True:
    Ni_card = False
else:
    Ni_card = True

if Only_visual is False and Ni_card is True:
    from GUI3_FINAL import App, name, number

# Choose the modality
Instructions = True
MVC_mood = True
Practice_1_mood = True
Practice_2_mood = True
Experiment_mood = True

if Only_visual is True:
    MVC_mood = False

# Screen
Full_screen = True
WIDTH = 1400
HEIGHT = 700
size = WIDTH, HEIGHT

# Stimuli parameters
# Colours
BLACK = (0, 0, 0)
WHITE = (200, 200, 200)
WHITE_2 = (170, 170, 170)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (69, 229, 33)
GREY = (167, 167, 167)
LIGHT_GREY = (120, 120, 120)
LIGHT_LIGHT_GREY = (160, 160, 160)
DARK_GREY = (50, 50, 50)
LIGHT_BLUE = (0, 255, 255)
LIGHT_YELLOW = (255, 255, 224)
SILVER = (192, 192, 192)

# Position
Screen_Col = LIGHT_GREY
text_color = BLACK
stim_circle_size = 45
Center = [(200, 425), (250, 425), (250, 375), (200, 375)]
# Permanent colour
Permanent_color = BLACK

after_response_time = 0.5

# Choose the jitter between the fixation and the stimulus start
jit_low = 0.35
jit_high = 0.55

# Force parameters
level_of_force_1 = 8  # % of the MVC average
level_of_force_2 = 13

lim_force_1 = 6
lim_force_2 = 7

# increase time (calibration)
force_increase_time = 1

'''
#####################################
#### IMPORTANT PARAMETERS  #####
###########################
'''
# MVC parameters
nr_MVC = 3
MVC_window = 3
# Number of trials in the second last part of the practice
trial_pr_comp = 4
# the time window in which a response is possible
response_window = 4

#######################
# Experiment parameters
N_blocks = 20
# N_blocks = 2

nr_intervals = 4
# nr_intervals = 1

# seconds to wait before restart each block (increase with the experiment)
# Wait_blocks = np.arange(10, 30, 1)
Wait_blocks = np.arange(10, N_blocks + 10, 1)

Pr_1_window = 6

#########
#################

# Experimental arrays
force_pool = []
force_pool_PR = []
lim_force_pool = []
lim_force_pool_PR = []
intervals_pool = []
intervals_pool_PR = []
Pre_stim_ITI_PR = []
Pre_stim_ITI = []
Gap_ITI_PR = []
Gap_ITI = []
nr_blocks = []

##### Smooth the signal #####
window_size = 45
# window_size_2 = 40
buffer = np.zeros(window_size)


def pool_creation():
    global force_pool
    global force_pool_PR
    global lim_force_pool
    global lim_force_pool_PR
    global intervals_pool_PR
    global Pre_stim_ITI_PR
    global Pre_stim_ITI
    global Gap_ITI_PR
    global Gap_ITI
    global intervals_pool
    global nr_blocks
    # global nr_intervals_block

    for n in range(2):
        if n == 0:
            ''' PRACTICE '''
            intervals = [1.5]
            nr_intervals_block = 4  # DO NOT CHANGE IT
            nr_blocks = 1  # ONLY ODD NUMBERS
        else:
            ''' REAL EXPERIMENT '''
            intervals = [0.8, 1.6, 2.4]
            nr_intervals_block = nr_intervals  # DO NOT CHANGE IT
            '''
            # IMPORTANT: if you use the block force condition, the numbers of blocks must be even number,
            # and half of the tot nr that you want
            # IMPORTANT: if you use the block force condition, the nr_intervals_block must be the double
            # of the number that you want
            '''
            # nr_blocks = 20  # ONLY ODD NUMBERS
            nr_blocks = N_blocks  # ONLY ODD NUMBERS

        if n == 0:
            ''' PRACTICE '''
            intervals_pool_PR = np.full((1, nr_intervals_block), intervals[0])
            force_pool_PR = np.full((1, nr_intervals_block), Experiment.force_level[1])
            lim_force_pool_PR = np.full((1, nr_intervals_block), Experiment.force_margin_f[1])
            Pre_stim_ITI_PR = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool_PR.shape[1])
            Pre_stim_ITI_PR = np.reshape(Pre_stim_ITI_PR, (nr_blocks, intervals_pool_PR.shape[1]))
            Gap_ITI_PR = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool_PR.shape[1])
            Gap_ITI_PR = np.reshape(Gap_ITI_PR, (nr_blocks, intervals_pool_PR.shape[1]))

        else:
            ''' REAL EXPERIMENT '''
            intervals_pool_1 = np.full((1, nr_intervals_block), intervals[0])
            intervals_pool_2 = np.full((1, nr_intervals_block), intervals[1])
            intervals_pool_3 = np.full((1, nr_intervals_block), intervals[2])
            intervals_pool = np.hstack((intervals_pool_1, intervals_pool_2, intervals_pool_3))
            intervals_pool = np.repeat(intervals_pool, nr_blocks, axis=0)
            rng = np.random.default_rng()
            intervals_pool = rng.permuted(intervals_pool, axis=1)
            force_pool_1 = np.full((nr_blocks // len(Experiment.force_level), intervals_pool.shape[1]),
                                   Experiment.force_level[0])
            force_pool_2 = np.full((nr_blocks // len(Experiment.force_level), intervals_pool.shape[1]),
                                   Experiment.force_level[1])
            force_pool = np.vstack((force_pool_1, force_pool_2))
            np.random.shuffle(force_pool)
            lim_force_pool = np.random.randn(*force_pool.shape)
            lim_force_pool[:, :] = force_pool[:, :]
            lim_force_pool[lim_force_pool == Experiment.force_level[0]] = Experiment.force_margin_f[0]
            lim_force_pool[lim_force_pool == Experiment.force_level[1]] = Experiment.force_margin_f[1]
            Pre_stim_ITI = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool.shape[1])
            Pre_stim_ITI = np.reshape(Pre_stim_ITI, (nr_blocks, intervals_pool.shape[1]))
            Gap_ITI = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool.shape[1])
            Gap_ITI = np.reshape(Gap_ITI, (nr_blocks, intervals_pool.shape[1]))


if not Only_visual and Ni_card is True:
    def Ni_data_collection(between_process_force_list):
        """
        Acquisition of the NI card signal
        :param :
        :return:
        """
        #
        sample_rate = 1024
        # Defining stream info:
        info_force = pylsl.stream_info('Force', 'EEG', 1, sample_rate, 'double64', '01A04310')
        force_outlet = pylsl.stream_outlet(info_force)

        with nidaqmx.Task() as task:
            task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
            task.timing.cfg_samp_clk_timing(sample_rate, sample_mode=AcquisitionType.CONTINUOUS,
                                            samps_per_chan=10)
            task.di_dig_fltr_enable = True
            while True:
                between_process_force_list.append(task.read())
                sample = pylsl.vectorf([task.read()])
                timestamps = pylsl.local_clock()
                force_outlet.push_sample(sample, timestamps)


# def Ni_data_collection2(between_process_list):
#     """
#     A function to be used as a sub-process.
#     Continously feeds an LSL stream with data drawn from the NI card.
#     :return:
#     '01A04310'
#     'myuid34234'
#     """
#     # srate = 512
#     srate = 1024
#     NI_srate = srate
#     # Defining stream info:
#     info_force = pylsl.stream_info('NI', 'EEG', 1, srate, 'float32', 'myuid34234')
#     force_outlet = pylsl.stream_outlet(info_force)
#     info_marker = pylsl.stream_info('Manual_Marker_Stream', 'EEG', 1, srate, 'float32', 'myuid34234')
#     manual_marker_stream = pylsl.stream_outlet(info_marker)
#
#     with nidaqmx.Task() as task:
#         task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
#         task.timing.cfg_samp_clk_timing(NI_srate, sample_mode=AcquisitionType.CONTINUOUS,
#                                         samps_per_chan=10)
#         start_time = pylsl.local_clock()
#         sent_samples = 0
#         while True:
#             elapsed_time = pylsl.local_clock() - start_time
#             required_samples = int(srate * elapsed_time) - sent_samples
#             for sample_ix in range(required_samples):
#                 # make a new random n_channels sample; this is converted into a
#                 # pylsl.vectorf (the data type that is expected by push_sample)
#                 mysample = [task.read()]
#                 print(task.read())
#                 mysample_marker = [triggered.value]
#                 # now send it
#                 force_outlet.push_sample(mysample)
#                 manual_marker_stream.push_sample(mysample_marker)
#             sent_samples += required_samples
#             # now send it and wait for a bit before trying again.
#
# def Ni_data_collection3(triggered):
#     """
#     A function to be used as a sub-process.
#     Continously feeds an LSL stream with data drawn from the NI card.
#     :return:
#     '01A04310'
#     'myuid34234'
#     """
#     srate = 512
#     # Defining stream info:
#     info_NI = pylsl.stream_info('NI', 'EEG', 1, srate, 'float32', 'myuid34234')
#     NI_outlet = pylsl.stream_outlet(info_NI)
#     info_marker = pylsl.stream_info('Manual_Marker_Stream', 'EEG', 1, srate, 'float32', 'myuid34234')
#     manual_marker_stream = pylsl.stream_outlet(info_marker)
#
#     with nidaqmx.Task() as task:
#         task.ai_channels.add_ai_voltage_chan("Dev1/ai2", terminal_config=TerminalConfiguration.RSE)
#         task.timing.cfg_samp_clk_timing(srate, sample_mode=AcquisitionType.CONTINUOUS,
#                                         samps_per_chan=10)
#         start_time = pylsl.local_clock()
#         sent_samples = 0
#         NI_buffer = np.zeros((10000, 1), dtype=np.float32)
#         markers_buffer = np.zeros((10000, 1), dtype=np.float32)
#         while True:
#             elapsed_time = pylsl.local_clock() - start_time
#             required_samples = int(srate * elapsed_time) - sent_samples
#             for sample_ix in range(required_samples):
#                 # make a new random n_channels sample; this is converted into a
#                 # pylsl.vectorf (the data type that is expected by push_sample)
#                 NI_buffer[sample_ix, 0] = task.read()
#                 markers_buffer[sample_ix, 0] = triggered.value
#                 # now send it
#             NI_outlet.push_chunk(NI_buffer[:required_samples])
#             manual_marker_stream.push_chunk(markers_buffer[:required_samples])
#             sent_samples += required_samples


class MotorReproductionTask(object):

    def __init__(self):
        pygame.init()
        pygame.mouse.set_visible(False)
        # screen parameters
        if Full_screen is False:
            self.screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

        self.font = pygame.font.SysFont("Georgia", 34)
        self.total_trial_num = 0
        self.trigg_outlet = trigg_outlet

        # experiments parameters
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx
        self.screen_centerx = self.screen.get_rect().centerx
        self.new_clock = 0
        # CSV file
        self.CSV_df_local = pd.DataFrame()
        self.MVC_CSV = pd.DataFrame()
        self.redo_trial = False
        # MVC
        self.subj_MVC = []  # updates later
        self.force_level = []  # updates later
        self.force_margin_f = []  # updates later
        self.force_margin_nf = []  # updates later

    """ BASE SCREENS """

    def display_text_on_screen(self, text_str='', text_str_2='', text_str_3='', text_str_4='', text_str_5=''):

        self.screen.fill(Screen_Col)
        pygame.display.update()

        text = self.font.render(text_str, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery - 70
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_2, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_3, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 70
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_4, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 140
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_5, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 250
        self.screen.blit(text, textrect)

        pygame.display.flip()

    def wait_for_press(self):
        """
        Wait until a key is pressed
        """
        pygame.event.clear()
        continue_flag = True
        while continue_flag:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        continue_flag = False
                        pygame.event.clear()
                        break
                    if event.key == pygame.K_ESCAPE:
                        # create CSV
                        if not Only_visual:
                            Experiment.CSV_df_local.to_csv(
                                csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv', index=False)
                        # End of the experiment
                        pygame.display.quit()
                        pygame.quit()
                        # close the stream
                        if not Only_visual:
                            if not EEG_laptop:
                                # close the process
                                Ni_collect_process.terminate()
                            if app.LabRecorder_var != 0:
                                s.sendall(b"stop\n")
                                os.system("taskkill /f /im LabRecorder.exe")
                            if app.Keyboard_var != 0:
                                os.system("taskkill /f /im Keyboard.exe")
                        exit()
                        # quit()

    """ INSTRUCTIONS """

    def opening_exp(self):
        self.display_text_on_screen(text_str='Hello and welcome to our experiment!!!',
                                    text_str_3='Wait for the experimenter!')
        self.wait_for_press()

    def MVC_instructions(self):
        self.display_text_on_screen(text_str='In this part, I will calculate your maximum voluntary contraction (MVC).',
                                    text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(text_str='You will a screen with the word "READY?" followed by a word "PRESS!".',
                                    text_str_2='When you see the word "PRESS!", you must press AS HARD AS YOU CAN the force transducer.',
                                    text_str_3='Press the sensor until you see the word "PRESS!" disappear from the screen.',
                                    text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='After that, you will have 7 second of a relaxation and a new trial will start.',
            text_str_2='You will perform 3 trials in total.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(text_str='Remember, press for all the period the word will appear on the screen.',
                                    text_str_5='To start the test, press SPACE')
        self.wait_for_press()

    def practice_inst(self, practice_part):
        if practice_part == 1:
            self.display_text_on_screen(text_str='We will start with a short practice.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='First, we will get familiar with the force element of the experiment.',
                text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='You will see a black empty circle in the center of the screen, with a white surround.',
                text_str_2='While you press on the sensor, a small grey dot will increase in position',
                text_str_3='Try to reach and stay inside the white layer!',
                text_str_5='press SPACE to continue')
            self.wait_for_press()
        if practice_part == 5:
            self.display_text_on_screen(text_str='Amazing!',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(text_str='Now that we know how to use our force.',
                                        text_str_2='We will learn now what to do in the experiment.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='As first, reach the right amount of force and stay stable, as we did before.',
                text_str_2='This time, the white surround will disappear after a short amount of time.',
                text_str_3='Reach the force quickly, you have a limited amount of time',
                text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='After the white circle disappeared, you will see respectively a gap period and a THICK BLACK CIRCLE.',
                text_str_2='Remember, during this period you are still maintaining the force as stable as possible.',
                text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='What you need to do is to REPRODUCE THE TIME PERIOD OF THE THICK BLACK CIRCLE.',
                text_str_2='After the black circle, you will see respectively another gap followed by a LIGHT GREY CIRCLE.',
                text_str_3='Start considering the reproduction time from the onset of the LIGHT GREY CIRCLE.',
                text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='When you think the white circle was on the screen for the same amount of time as the black circle was,',
                text_str_2='PRESS THE "A" KEY on the keyboard.',
                text_str_3='After the button press, a screen will tell you to release the force from the sensor.',
                text_str_4='DO NOT release the force before you see the word RELEASE on the screen.',
                text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='IMPORTANT!',
                text_str_2='1) you will have to maintain the force stable (otherwise, repeat the trial).',
                text_str_3='2) you will have certain amount of time to reach the force level (otherwise, repeat the trial).',
                text_str_4='3) start pressing after the word "ready?", when the circle will appear on the screen.',
                text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='As last, at the end of each block you will have a question: "how effortful was this block?".',
                text_str_2='Write a nr from 1 to 100, where 1 means very easy/not fatiguing at all and 100 is very hard/very fatiguing.',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(text_str='Ready?',
                                        text_str_5='To continue, press SPACE')
            self.wait_for_press()

        if practice_part == 7:
            self.display_text_on_screen(text_str='You finished the Practice!',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()

        '''
        ########################
        Experiment instructions
        ########################
        '''

    def exp_instructions(self):
        self.display_text_on_screen(
            text_str='WONDERFUL!',
            text_str_2='You are ready for the main part!',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='Throughout the experiment you will have breaks in which you can relax a bit.',
            text_str_2='You cannot restart a new block of trial before 15 sec from the previous one.',
            text_str_3='After 15 secs, you can restart automatically a new trial pressing SPACE.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='The last 2 important points:',
            text_str_2='1) Try TO NOT COUNT during the trials, or to not use other strategies (ex. tapping with your '
                       'feet or with the other hand).',
            text_str_3='2) Leave your arms on the armrests within the block period. You can rest it during the breaks.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='You can call the experimenter in every moment during the experiment.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(text_str='Ready?',
                                    text_str_5='To continue, press SPACE')
        self.wait_for_press()

    """ BASIC DEFINITIONS """

    def does_he_want_out(self, manual=False):
        """
        Checks last pygame events to see if ESCAPE button was presses.
        if so, moves to the exit screen.
        """
        flag = True
        if not manual:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        # Trigger for the end of the experiment
                        trigg_outlet.push_sample(['Exp_end'])
                        # Experiment.display_text_on_screen(text_str='Good! You finished the experiment',
                        #                                   text_str_5='to continue, Press SPACE key')
                        # Experiment.wait_for_press()
                        # create CSV
                        Experiment.CSV_df_local.to_csv(
                            csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv', index=False)
                        # End of the experiment
                        pygame.display.quit()
                        pygame.quit()
                        # close the stream
                        if not Only_visual and not EEG_laptop:
                            if not Only_visual:
                                if not EEG_laptop:
                                    # close the process
                                    Ni_collect_process.terminate()
                                if app.LabRecorder_var != 0:
                                    s.sendall(b"stop\n")
                                    os.system("taskkill /f /im LabRecorder.exe")
                                if app.Keyboard_var != 0:
                                    os.system("taskkill /f /im Keyboard.exe")
                        exit()
                    # quit()
        else:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_e:
                        flag = False

            return flag

    """ MVC DEFINITIONS """

    def mvc_collect(self):
        """
        Create the bar on the screen and collect each time the mean of the force
        """
        self.does_he_want_out()
        mvc_press = []
        t_end = pylsl.local_clock() + MVC_window
        while pylsl.local_clock() < t_end:
            force = between_process_force_list[-1]
            # Collect the force
            mvc_press.append(force)
        self.subj_MVC.append(np.max(mvc_press))

    def mvc_trial(self, mcv_trial_num):
        self.does_he_want_out()
        self.MVC_CSV.loc[mcv_trial_num, 'Trial'] = str(mcv_trial_num + 1)
        if mcv_trial_num == 1:
            self.display_text_on_screen(text_str='To start the trial, press space!')
            self.wait_for_press()
        self.display_text_on_screen(text_str='Ready?')
        self.wait_code(1)
        self.display_text_on_screen(text_str='3')
        self.wait_code(1)
        self.display_text_on_screen(text_str='2')
        self.wait_code(1)
        self.display_text_on_screen(text_str='1')
        self.wait_code(1)
        self.display_text_on_screen(text_str='PRESS!')
        self.wait_code(0.5)
        self.trigg_outlet.push_sample(["MVC_press_start"])
        self.mvc_collect()
        self.trigg_outlet.push_sample(['MVC_press_end'])
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        self.wait_code(0.7)
        self.display_text_on_screen(text_str='RELAX!')
        # Code to change
        self.wait_code(5)

    def smooth_signal(self, new_value, first_buff):

        global buffer

        if first_buff is True:
            buffer = np.zeros(window_size)

        # Shift the buffer by one position to the left
        buffer[:-1] = buffer[1:]

        # Add the new value to the buffer
        buffer[-1] = new_value

        # Compute the rolling average
        smoothed_value = np.mean(buffer)

        return smoothed_value

    """ PRACTICE DEFINITIONS """

    def practice_force_calibration(self):
        self.permanent_display()
        force_level = self.force_level[1]
        calibration = True
        first_buff = True
        timeout_end = pylsl.local_clock() + Pr_1_window
        while calibration:
            force = between_process_force_list[-1]
            smoothed_signal = []
            smoothed_force = self.smooth_signal(force, first_buff)
            smoothed_signal.append(smoothed_force)
            actual_force = smoothed_signal[-1]
            reference_circle_size = stim_circle_size
            first_buff = False
            updated_circle_position = round(actual_force * (reference_circle_size / force_level))
            pygame.draw.circle(self.screen, DARK_GREY,
                               (self.screen.get_rect().centerx,
                                self.screen.get_rect().centery - updated_circle_position), 5)
            pygame.display.flip()
            self.force_display()
            if pylsl.local_clock() > timeout_end:
                break

    """ EXPERIMENT DEFINITIONS """

    def permanent_display(self, color_circle=Permanent_color, size_circle=stim_circle_size):
        """
        Displays a fixation dot.
        :param color_circle:
        :param size_circle:
        :return:
        """
        pygame.event.clear()
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.draw.circle(self.screen, color_circle, (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                           size_circle, width=2)
        pygame.display.flip()

    def force_display(self):
        """
        Displays a fixation dot.
        :return:
        """
        pygame.event.clear()
        pygame.draw.circle(self.screen, Screen_Col,
                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                           stim_circle_size - 2)
        pygame.draw.circle(self.screen, Screen_Col,
                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                           stim_circle_size + 75, width=60)
        pygame.draw.circle(self.screen, LIGHT_LIGHT_GREY,
                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                           stim_circle_size + 18, width=18)

    def stimuli_display(self, stim_nr, stim_side, mark):

        """
        Displays the stimuli on screen.
        :param stim_side:
        :param mark:
        :param stim_nr:
        :return:
        """
        # Display the stimuli for period of time
        pygame.event.clear()
        # show the stimulus
        if stim_side == "ons":
            if stim_nr == "stim_EI":
                pygame.draw.circle(self.screen, BLACK,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   stim_circle_size, width=7)
            else:
                pygame.draw.circle(self.screen, WHITE_2,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   stim_circle_size, width=6)
            if stim_nr == "stim_EI" and mark is True:
                self.CSV_df_local.loc[self.total_trial_num, 'stim1_ons'] = pylsl.local_clock()
                self.trigg_outlet.push_sample(['stim1_ons'])
            elif stim_nr == "stim_RI":
                self.new_clock = pylsl.local_clock()
                if mark is True:
                    self.CSV_df_local.loc[self.total_trial_num, 'stim2_ons'] = pylsl.local_clock()
                    self.trigg_outlet.push_sample(['stim2_ons'])
            pygame.display.flip()
        else:
            if stim_nr == "stim_EI" and mark is True:
                self.permanent_display()
                self.CSV_df_local.loc[self.total_trial_num, 'stim1_offs'] = pylsl.local_clock()
                self.trigg_outlet.push_sample(['stim1_offs'])
            elif stim_nr == "stim_RI":
                self.new_clock = pylsl.local_clock()
                if mark is True:
                    self.CSV_df_local.loc[self.total_trial_num, 'stim2_offs'] = pylsl.local_clock()
                    self.trigg_outlet.push_sample(['stim2_offs'])

    def fatigue_display(self):

        fat_screen = True
        self.display_text_on_screen(text_str='How effortful was the block?',
                                    text_str_2='(write from 1 and 100)')
        pygame.display.flip()
        effort_value = []

        while fat_screen:
            event = pygame.event.wait()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    effort_value.append(1)
                elif event.key == pygame.K_2:
                    effort_value.append(2)
                elif event.key == pygame.K_3:
                    effort_value.append(3)
                elif event.key == pygame.K_4:
                    effort_value.append(4)
                elif event.key == pygame.K_5:
                    effort_value.append(5)
                elif event.key == pygame.K_6:
                    effort_value.append(6)
                elif event.key == pygame.K_7:
                    effort_value.append(7)
                elif event.key == pygame.K_8:
                    effort_value.append(8)
                elif event.key == pygame.K_9:
                    effort_value.append(9)
                elif event.key == pygame.K_0:
                    effort_value.append(0)
                elif event.key == pygame.K_SPACE:
                    # stimulus offset
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
                    fat_screen = False

                self.display_text_on_screen(text_str='How effortful was the block?',
                                            text_str_2='(write from 1 and 100)',
                                            text_str_4='Effort: ' + ''.join(map(str, effort_value)))
                pygame.display.flip()

        self.CSV_df_local.loc[self.total_trial_num, 'fatigue_level'] = ''.join(map(str, effort_value))

        '''
        #####################
        Practice definitions
        #####################
        '''

    def force_calibration(self, zone, force_level, SOA, mark, pr_cal=False):

        """
        :return:
        """

        calibration = True
        time_cal_start = pylsl.local_clock()
        time_cal_end = time_cal_start + force_increase_time
        force = between_process_force_list[-1]
        reference_circle_size = stim_circle_size
        updated_circle_position = round(force * (reference_circle_size / force_level))
        pygame.draw.circle(self.screen, DARK_GREY,
                           (self.screen.get_rect().centerx,
                            self.screen.get_rect().centery - updated_circle_position), 5)

        # calibration parameters
        Low_cal_lim = force_level - (force_level / 7)
        High_cal_lim = force_level + (force_level / 3)
        cal_start_mark = True
        time_buff_start = True
        smoothed_signal = []
        first_buff = True
        if zone == 1:
            self.permanent_display()
            while calibration:

                self.does_he_want_out()
                force = between_process_force_list[-1]
                smoothed_force = self.smooth_signal(force, first_buff)
                smoothed_signal.append(smoothed_force)
                actual_force = smoothed_signal[-1]
                reference_circle_size = stim_circle_size
                first_buff = False

                if actual_force < 0.1:
                    cal_start_mark = True
                    self.does_he_want_out()
                    pygame.draw.circle(self.screen, Screen_Col,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       reference_circle_size - 1)
                    self.force_display()
                    pygame.draw.circle(self.screen, DARK_GREY,
                                       (self.screen.get_rect().centerx,
                                        self.screen.get_rect().centery), 5)
                    pygame.display.flip()
                else:
                    if mark is True and cal_start_mark is True:
                        self.trigg_outlet.push_sample(['force_increase_ons'])
                        self.CSV_df_local.loc[self.total_trial_num, 'force_increase_ons'] = pylsl.local_clock()
                        cal_start_mark = False
                    if time_buff_start is True:
                        time_cal_start = pylsl.local_clock()
                        time_cal_end = time_cal_start + force_increase_time
                        time_buff_start = False
                    if pylsl.local_clock() < time_cal_end:
                        self.does_he_want_out()
                        pygame.draw.circle(self.screen, Screen_Col,
                                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                           reference_circle_size - 1)
                        updated_circle_position = round(actual_force * (reference_circle_size / force_level))
                        self.force_display()
                        pygame.draw.circle(self.screen, DARK_GREY,
                                           (self.screen.get_rect().centerx,
                                            self.screen.get_rect().centery - updated_circle_position), 5)
                        pygame.display.flip()
                    else:
                        if Low_cal_lim < actual_force < High_cal_lim:
                            pygame.draw.circle(self.screen, Screen_Col,
                                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                               stim_circle_size - 1)
                            pygame.display.flip()
                            self.permanent_display()
                            if mark is True:
                                self.trigg_outlet.push_sample(['force_increase_offs'])
                                self.CSV_df_local.loc[self.total_trial_num, 'force_increase_offs'] = pylsl.local_clock()
                            break
                        else:
                            if pr_cal is True:
                                break
                            else:
                                self.display_text_on_screen('STAY INSIDE THE WHITE CIRCLE!')
                                self.wait_code(0.7)
                                self.redo_trial = True
                                break
        else:
            K_p = False
            while calibration:
                actual_force = between_process_force_list[-1]
                if actual_force <= force_level - Low_cal_lim:
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
                    self.display_text_on_screen(text_str='DO NOT RELEASE THE FORCE BEFORE PRESSING THE KEY!')
                    self.wait_code(0.7)
                    self.redo_trial = True
                    break
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:  # RESPONSE
                            K_p = True
                            self.trigg_outlet.push_sample(['time_key_press'])
                            self.CSV_df_local.loc[self.total_trial_num, 'time_key_press'] = pylsl.local_clock()
                            # stimulus offset
                            self.screen.fill(Screen_Col)
                            pygame.display.flip()
                            calibration = False
            # response window
            self.wait_code(after_response_time, indicator=True, foreperiod=SOA, K_press=K_p)

    def wait_code(self, wait_period, force_level=0, force_limit=0, indicator=False, foreperiod=False, K_press=False):
        response_flag = False
        timeout_end = pylsl.local_clock() + wait_period
        while pylsl.local_clock() < timeout_end:
            if pylsl.local_clock() > timeout_end:
                break

            '''
            in case it is the response of the participant, we don't want to give him a notice that the force was too low 
            and make him redo the trial.
          -  the response_flag ensures that if a drop comes after 0.5 time of the foreperiod time then it is a valid 
            response, and eliminates the warning and redoing of the trial.
            The response_flag is False by default. only when it is the response window, which means there is a value in 
            the foreperiod
            (foreperiod != False) this will happen.
            '''

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_a:
                        K_press = True
                        self.trigg_outlet.push_sample(['key_press'])

            if foreperiod is not False:
                if pylsl.local_clock() - self.new_clock <= foreperiod + response_window:
                    response_flag = True

                elif pylsl.local_clock() - self.new_clock > foreperiod + response_window:
                    print(pylsl.local_clock() - self.new_clock)
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
                    self.redo_trial = True
                    self.display_text_on_screen(text_str='TOO SLOW!',
                                                text_str_2='stay inside the response window')
                    self.wait_code(0.7)
                    break

            if indicator is True and response_flag is False:
                actual_force = between_process_force_list[-1]
                if actual_force >= force_level + force_limit:
                    self.permanent_display()
                    clip = pygame.Rect((0, 0, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    self.wait_code(0.5)
                    self.display_text_on_screen('Redo trial')
                    self.wait_code(0.5)
                    self.redo_trial = True
                    break
                elif actual_force <= force_level - force_limit:
                    self.permanent_display()
                    clip = pygame.Rect(
                        (0, self.screen_centery, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    self.wait_code(0.5)
                    self.display_text_on_screen('Redo trial')
                    self.wait_code(0.5)
                    self.redo_trial = True
                    break

                if K_press is True:
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
                    self.display_text_on_screen(text_str='DO NOT PRESS THE KEY IN ADVANCE!')
                    self.wait_code(0.7)
                    self.redo_trial = True
                    break
        timeout_end = pylsl.local_clock() + wait_period

    def practice_2(self):

        self.practice_inst(practice_part=1)
        self.practice_force_calibration()

    def run_trial(self, T_SOA, PreStim, gap_time, force_level, force_lim, Trial_nr, Pr, Curr_block):

        self.does_he_want_out()  # checks if ESCAPE was pressed
        self.total_trial_num = self.total_trial_num + 1
        self.CSV_df_local.loc[self.total_trial_num, 'Trial'] = self.total_trial_num

        if Pr == 0:
            self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(0)
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(1)

        self.CSV_df_local.loc[self.total_trial_num, 'Foreperiod'] = str(T_SOA)
        self.CSV_df_local.loc[self.total_trial_num, 'force_lvl'] = str(force_level)
        self.CSV_df_local.loc[self.total_trial_num, 'force_lim'] = str(force_lim)
        self.CSV_df_local.loc[self.total_trial_num, 'Block'] = str(Curr_block)

        # ------- TRIAL STARTS --------- #
        self.CSV_df_local.loc[self.total_trial_num, 'trial_start'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['trial_start'])
        self.wait_code(0.2)

        self.display_text_on_screen(text_str='Ready?')
        self.wait_code(0.7)
        # permanent display
        self.permanent_display()
        if not Only_visual:
            # Force calibration start
            self.force_calibration(1, force_level, T_SOA, True)
            if not self.redo_trial:
                # First gap (before the 1st stimulus)
                self.wait_code(PreStim, force_level, force_lim, indicator=True, K_press=False)
                if not self.redo_trial:
                    self.stimuli_display("stim_EI", "ons", True)
                    self.wait_code(T_SOA, force_level, force_lim, indicator=True, K_press=False)
                    self.stimuli_display("stim_EI", "offs", True)
                    if not self.redo_trial:
                        # Second gap (before the 2nd stimulus)
                        self.wait_code(gap_time, force_level, force_lim, indicator=True, K_press=False)
                        if not self.redo_trial:
                            self.stimuli_display("stim_RI", "ons", True)
                            if not Only_visual:
                                # Force calibration end
                                self.force_calibration(2, force_level, T_SOA, True)
                                if not self.redo_trial:
                                    self.stimuli_display("stim_RI", "offs", True)

            # release finger
            self.display_text_on_screen(text_str='RELEASE')
            self.wait_code(0.6)

            if self.redo_trial:
                self.redo_trial = False
                self.trigg_outlet.push_sample(['trial_end'])
                self.CSV_df_local.loc[self.total_trial_num, 'trial_end'] = pylsl.local_clock()
                self.CSV_df_local.loc[self.total_trial_num, 'bad_trial'] = 1
                self.run_trial(T_SOA, PreStim, gap_time, force_level, force_lim, Trial_nr, Pr, Curr_block)
                self.wait_code(0.4)
            else:
                self.CSV_df_local.loc[self.total_trial_num, 'trial_end'] = pylsl.local_clock()
                self.trigg_outlet.push_sample(['trial_end'])
                self.CSV_df_local.loc[self.total_trial_num, 'bad_trial'] = 0
                self.wait_code(0.4)

            Trial_nr = Trial_nr + 1
            # if Pr == 0 and Trial_nr == nr_intervals * 3:
            if Trial_nr == nr_intervals * 3:
                self.fatigue_display()


if __name__ == '__main__':

    ''' CREATION TRIGGER STREAM'''

    trigg_info = pylsl.stream_info('My_Markers', 'Markers', 1, 0, 'string', '1367D1')
    trigg_outlet = pylsl.stream_outlet(trigg_info)

    ''' RECORDING PROCEDURE'''
    mgr = multiprocessing.Manager()
    between_process_force_list = mgr.list()

    if not Only_visual and Ni_card is True:
        Ni_collect_process = multiprocessing.Process(target=Ni_data_collection, args=(between_process_force_list,))

    if not Only_visual:
        app = App(LabRecorder_path, Keyboard_path, Ni_collect_process)
        app.root.mainloop()

        if app.Quit_var == 0:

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
            else:
                s = socket.create_connection(("", 22345))

        else:
            quit()

    ''' EXPERIMENT START '''

    Experiment = MotorReproductionTask()
    Experiment.trigg_outlet = trigg_outlet
    pygame.mouse.set_visible(False)
    Experiment.opening_exp()

    '''
    ###############################
     ##### MVC task #######
    ###############################
    '''
    if MVC_mood is True:
        trigg_outlet.push_sample(['MVC_start'])
        if Instructions is True:
            trigg_outlet.push_sample(['MVC_instr_start'])
            Experiment.MVC_instructions()
            trigg_outlet.push_sample(['MVC_instr_end'])
            for i in range(nr_MVC):
                Experiment.mvc_trial(i)
                Experiment.MVC_CSV.loc[i, 'MVC'] = Experiment.subj_MVC[i]
        # Calculate the mean of the peaks
        Experiment.subj_MVC_mean = np.mean(Experiment.subj_MVC)
        Experiment.MVC_CSV.loc[nr_MVC, 'MVC_mean'] = Experiment.subj_MVC_mean
        Experiment.MVC_CSV.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + 'MVC' + '.csv', index=False)
        trigg_outlet.push_sample(['MVC_end'])

        """ Here are set the force parameters for the experiment """
        Baseline = 0
        Low_force_lvl = (Experiment.subj_MVC_mean * level_of_force_1) / 100
        High_force_lvl = (Experiment.subj_MVC_mean * level_of_force_2) / 100
        Low_force_lim = (Experiment.subj_MVC_mean * lim_force_1) / 100
        High_force_lim = (Experiment.subj_MVC_mean * lim_force_2) / 100
        Maximum_value = Experiment.subj_MVC_mean  # detect maximum voltage

        """ FINAL VALUES """
        Experiment.force_level = [Low_force_lvl, High_force_lvl]
        Experiment.force_margin_f = [Low_force_lim, High_force_lim]
    else:
        Experiment.force_level = [0.6, 0.8]
        Experiment.force_margin_f = [0.5, 0.7]

    '''
      ##### Trials pool creation #######
    '''

    pool_creation()

    '''
    ###############################
     ##### PRACTICE #######
    ###############################
    '''
    if Practice_1_mood is True:
        Practice = 1
        trigg_outlet.push_sample(['Pr_start'])
        Experiment.practice_2()
    if Practice_2_mood is True:
        Practice = 1
        Experiment.practice_inst(practice_part=5)
        for Active_trial in range(len(intervals_pool_PR[0])):
            trial_SOA = intervals_pool_PR[0][Active_trial]
            Trial_PreStim = Pre_stim_ITI_PR[0][Active_trial]
            Trial_gap = Gap_ITI_PR[0][Active_trial]
            Trial_force = force_pool_PR[0][Active_trial]
            Trial_force_lim = lim_force_pool_PR[0][Active_trial]
            Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_gap, Trial_force, Trial_force_lim, Active_trial,
                                 Practice, 0)
            Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                           index=False)
        Experiment.practice_inst(practice_part=7)
        trigg_outlet.push_sample(['Pr_end'])

    '''
    ###############################
     ##### MAIN EXPERIMENT #######
    ###############################
    '''
    if Experiment_mood is True:
        Practice = 0
        if Instructions is True:
            Experiment.exp_instructions()
        trigg_outlet.push_sample(['Exp_start'])
        Nr_curr_block = 0
        for Active_Block in range(len(intervals_pool)):

            for Active_trial in range(len(intervals_pool[0])):
                trial_SOA = intervals_pool[Active_Block][Active_trial]
                Trial_PreStim = Pre_stim_ITI[Active_Block][Active_trial]
                Trial_gap = Gap_ITI[Active_Block][Active_trial]
                Trial_force = force_pool[Active_Block][Active_trial]
                Trial_force_lim = lim_force_pool[Active_Block][Active_trial]
                Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_gap, Trial_force, Trial_force_lim, Active_trial,
                                     Practice, Nr_curr_block + 1)
                # Save CSV
                Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                               index=False)
            if Active_Block == len(intervals_pool) - 1:
                trigg_outlet.push_sample(['Exp_end'])
                Experiment.display_text_on_screen(text_str='Good! You finished the experiment',
                                                  text_str_5='to continue, Press SPACE key')
                Experiment.wait_for_press()
            else:
                trigg_outlet.push_sample(['Block_end'])
                Experiment.wait_code(0.001)
                trigg_outlet.push_sample(['Break_start'])
                Nr_curr_block = Nr_curr_block + 1
                Experiment.display_text_on_screen(text_str='Good! Take a break',
                                                  text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                                  text_str_4='Wait...')
                #  mandatory pause during the break (increase during the experiment)
                Experiment.wait_code(Wait_blocks[Active_Block])
                Experiment.display_text_on_screen(
                    text_str='If you fell that you need to relax more, take your time.',
                    text_str_2='Check that the electrodes are not detached (stick them)',
                    text_str_3='Lay down your left hand with the index finger on the button "A"',
                    text_str_5='To continue, Press SPACE key')
                Experiment.wait_for_press()
                trigg_outlet.push_sample(['Break_end'])
                Experiment.wait_code(0.001)
                trigg_outlet.push_sample(['Block_start'])

        Experiment.display_text_on_screen(text_str='Thanks for the participation :)',
                                          text_str_2='Call the experimenter')
        Experiment.wait_for_press()

    # To be sure that the data are saved
    time.sleep(3)
    # End of the experiment
    pygame.display.quit()
    pygame.quit()
    # # close the stream
    if not Only_visual:
        if not EEG_laptop:
            # close the process
            Ni_collect_process.terminate()
        if app.LabRecorder_var != 0:
            # s.sendall(b"stop\n")
            os.system("taskkill /f /im LabRecorder.exe")
        if app.Keyboard_var != 0:
            os.system("taskkill /f /im Keyboard.exe")
    #
    exit()
    # quit()
