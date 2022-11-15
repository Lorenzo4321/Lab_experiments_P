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
import itertools
import subprocess
import matplotlib.pyplot as plt

at_lab = True
Display2_pc = True
EEG_laptop = True

# Paths programs needed
if at_lab is True and Display2_pc is True:
    LabRecorder_path = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\scripts\Exp_codes" \
                       r"\LabRec\LabRecorder_Disp2_HBFS.lnk "
    Keyboard_path = r"c:\Users\owner\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_local = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2" \
                       r"\HBFS\CSV\\ "
elif at_lab is True and Display2_pc is False:
    LabRecorder_path = r"c:\...\Force_experiments_P\scripts\Exp_codes\LabRec\LabRecorder_Tests.lnk"
    Keyboard_path = r"D:\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_local = r"C:\Users\lorenzog\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"
else:
    LabRecorder_path = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\scripts\Exp_codes\LabRec" \
                       r"\LabRecorder_Tests.lnk "
    csv_output_local = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\data\Local\HBFS\CSV\\"

# Visualize only visual task
Only_visual = False
if Only_visual is True:
    # Force recording
    Ni_card = False
else:
    # Force recording
    Ni_card = True

if Only_visual is False and Ni_card is True:
    from GUI3_FINAL import App, name, number

# Choose the modality
Instructions = True  # False = skip the instructions
Practice_mood = True
Experiment_mood = True
MVC_mood = False

if Only_visual is True:
    MVC_mood = False

# Screen
Full_screen = False
WIDTH = 1400
HEIGHT = 700
size = WIDTH, HEIGHT

# Stimuli parameters
# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (69, 229, 33)
GREY = (167, 167, 167)
LIGHT_GREY = (120, 120, 120)
LIGHT_LIGHT_GREY = (140, 140, 140)
DARK_GREY = (50, 50, 50)
LIGHT_BLUE = (0, 255, 255)

# Position
Screen_Col = LIGHT_GREY
text_color = WHITE
stim_circle_size = 30
fixation_size = 4
fixation_length = 0.3
Center = [(200, 425), (250, 425), (250, 375), (200, 375)]
# Permanent colour
Permanent_color = BLACK
Permanent_size = 30

# Stimuli parameters
Stimulus_length = 0.1
fixation_time = 0.4  # amount of time the fixation point is displayed
inter_trial_delay = 0.4  # delay between end of trial and fixation of the next trial.
after_response_time = 0.8

Wait_blocks = 15  # seconds to wait before restart each block

# Choose if having the feedback on the response
Feedback = [1]
# Choose the jitter between the fixation and the stimulus start
# jit_low = 1
# jit_high = 1.5
# Choose the jitter between the fixation and the stimulus start
# rep_jit_low = 2
# rep_jit_high = 5

# MVC parameters
nr_MVC = 3
MVC_window = 3
MVC_threshold = 0.5  # what is the limited force to be considered a press

# Force parameters
used_force = 30  # % of the MVC average
lim_force_high = 23
lim_force_low = 23
lim_no_force_high = 5
lim_no_force_low = 5

# the time window in which a response is possible
response_window = 4

# practice paramete rs
num_task_practice = 6

# gradient colours (during force increase)
Low_grad_col = 30
High_grad_col = 220
Ref_grad_col = 170

# Experimental arrays
force_pool = []
force_pool_PR = []
foreperiods_pool_PR = []
Pre_stim_ITI_PR = []
Pre_stim_ITI = []
foreperiods_pool = []
nr_blocks = []

def pool_creation():
    global force_pool
    global force_pool_PR
    global foreperiods_pool_PR
    global Pre_stim_ITI_PR
    global Pre_stim_ITI
    global foreperiods_pool
    global nr_blocks
    for n in range(2):
        if n == 0:
            ''' PRACTICE '''
            foreperiods = [2.5]
            nr_foreperiods_block = 6  # DO NOT CHANGE IT
            nr_blocks = 2  # ONLY ODD NUMBERS
        else:
            ''' REAL EXPERIMENT '''
            foreperiods = [2, 3, 4]
            nr_foreperiods_block = 4  # DO NOT CHANGE IT
            '''
            # IMPORTANT: if you uPse the block force condition, the numbers of blocks must be even number,
            # and half of the tot nr that you want
            # IMPORTANT: if you use the block force condition, the nr_foreperiods_block must be the double
            # of the number that you want
            '''
            nr_blocks = 16  # ONLY ODD NUMBER

        if n == 0:
            ''' PRACTICE '''
            foreperiods_pool = np.full((1, nr_foreperiods_block), foreperiods[0])
            foreperiods_pool = np.repeat(foreperiods_pool, nr_blocks, axis=0)
            rng = np.random.default_rng()
            foreperiods_pool_PR = rng.permuted(foreperiods_pool, axis=1)
            force_pool_1 = np.full((nr_blocks // len(Experiment.force_level), foreperiods_pool.shape[1]),
                                   Experiment.force_level[0])
            force_pool_2 = np.full((nr_blocks // len(Experiment.force_level), foreperiods_pool.shape[1]),
                                   Experiment.force_level[1])
            force_pool_PR = np.vstack((force_pool_2, force_pool_1))
            Pre_stim_ITI_PR = np.full((nr_blocks, foreperiods_pool_PR.shape[1]), 1.5)
        else:
            ''' REAL EXPERIMENT '''
            foreperiod_pool_1 = np.full((1, nr_foreperiods_block), foreperiods[0])
            foreperiod_pool_2 = np.full((1, nr_foreperiods_block), foreperiods[1])
            foreperiod_pool_3 = np.full((1, nr_foreperiods_block), foreperiods[2])
            foreperiods_pool = np.hstack((foreperiod_pool_1, foreperiod_pool_2, foreperiod_pool_3))
            foreperiods_pool = np.repeat(foreperiods_pool, nr_blocks, axis=0)
            rng = np.random.default_rng()
            foreperiods_pool = rng.permuted(foreperiods_pool, axis=1)
            force_pool_1 = np.full((nr_blocks // len(Experiment.force_level), foreperiods_pool.shape[1]),
                                   Experiment.force_level[0])
            force_pool_2 = np.full((nr_blocks // len(Experiment.force_level), foreperiods_pool.shape[1]),
                                   Experiment.force_level[1])
            force_pool = np.vstack((force_pool_1, force_pool_2))
            np.random.shuffle(force_pool)
            Pre_stim_ITI = np.full((nr_blocks, foreperiods_pool.shape[1]), 1.5)


if not Only_visual and Ni_card is True:
    def Ni_data_collection(between_process_force_list):
        """
        Acquisition of the NI card signal
        :param between_process_force_list:
        :return:
        """

        sample_rate = 1024
        # Defining stream info:
        info_force = pylsl.stream_info('Force', 'EEG', 1, sample_rate, 'double64', '01A04310')
        force_outlet = pylsl.stream_outlet(info_force)

        with nidaqmx.Task() as task:
            task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
            task.timing.cfg_samp_clk_timing(sample_rate, sample_mode=AcquisitionType.CONTINUOUS,
                                            samps_per_chan=10)
            while True:
                between_process_force_list.append(task.read())
                sample = pylsl.vectorf([task.read()])
                timestamps = pylsl.local_clock()
                force_outlet.push_sample(sample, timestamps)

elif not Only_visual and Ni_card is False:
    def fake_data(between_process_force_list):
        """
        Fake data instead of NI card collection proccess.
        Allows to run the code witout the NI card.
        Fake_force = int, in voltage.
        :return:
        """
        streams = pylsl.resolve_stream()
        info = pylsl.stream_info('Force', 'Data', 1, 1000, 'float32')
        outlet = pylsl.stream_outlet(info)
        fake_force = 2
        while True:
            between_process_force_list.append(fake_force)


class Motor_reproduction_task(object):

    def __init__(self):
        pygame.init()
        pygame.mouse.set_visible(False)
        # screen parameters
        if Full_screen is False:
            self.screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

        self.font = pygame.font.SysFont("Arial", 30)
        self.colors = {'Blue': BLUE, "Red": RED}
        self.total_trial_num = 0
        self.cur_key = ''
        self.trigg_outlet = ''

        # experiments parameters
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx
        self.screen_centerx = self.screen.get_rect().centerx
        # CSV file
        self.CSV_df_local = pd.DataFrame()
        self.MVC_CSV = pd.DataFrame()
        self.redo_trial = False
        # MVC
        self.subj_MVC = []  # updates later
        self.force_level = False  # updates later
        self.force_margin_f = False  # updates later
        self.force_margin_nf = False  # updates later

    def display_text_on_screen(self, text_str='', text_str_2='', text_str_3='', text_str_4='', text_str_5=''):

        self.screen.fill(Screen_Col)
        pygame.display.flip()

        text = self.font.render(text_str, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery - 50
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_2, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_3, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 50
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_4, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 100
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_5, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 150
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
                        self.cur_key = "SPACE"
                        continue_flag = False
                        pygame.event.clear()
                        # return cur_key
                        break
                    if event.key == pygame.K_ESCAPE:
                        # create CSV
                        if not Only_visual:
                            Experiment.CSV_df_local.to_csv(
                                csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv', index=False)
                        # End of the experiment
                        pygame.display.quit()
                        pygame.quit()
                        exit()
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
                        quit()

    def MVC_instructions(self):
        self.display_text_on_screen(text_str='Hello and welcome to our experiment!!!',
                                    text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='In this part, I will calculate your maximum voluntary contraction (MVC).',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='You will a screen with the word "READY?" followed by a yellow bar.',
            text_str_2='When you see the yellow bar, you must press AS MUCH AS YOU CAN the '
                       'force transducer',
            text_str_3='A red line inside the yellow bar  will show you how much force are you currently using',
            text_str_4='you should try to reach the top of the bar!',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='When the bar is gone, you will have 7 second of a relaxation. After that, a new trial will start.',
            text_str_2='You will perform 3 trials in total.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='Remember, press for all the period in which the bar will appear on the screen.',
            text_str_5='To start the test, press SPACE')
        self.wait_for_press()

    def practice_inst(self, practice_part):

        if practice_part == 1:
            self.display_text_on_screen(text_str='We will start with a short practice.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(text_str='First, we will get familiar with the force element of the experiment.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(text_str='You will see a circle.',
                                        text_str_2='The stroger you press on the sensor the darker it will get.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(text_str='Lets try it out! play around with the pressure on the sensor.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()

        if practice_part == 2:
            self.display_text_on_screen(text_str='Great!',
                                        text_str_2='Now, you will have the same circle, but when you reach a specific amount of force,',
                                        text_str_3='a red dot will appear.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen('This red dot in the middle tells you that you reached the right amount of force.',
                                        text_str_2='Try to FEEL AT WHAT FORCE THE RED DOT APPEARS. keep the red dot steady for as long as possible!',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()

        if practice_part == 3:
            self.display_text_on_screen(text_str='Wonderful!',
                                        text_str_2='Now we will make sure you can keep a stable force.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='We will do the same thing, only if you slightly change the amount of force - the circle will become red.',
                text_str_2='If you put MORE force, the UPPER half will be red.',
                text_str_3='If you put LESS force, the LOWER half will be red',
                text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(text_str='Try to stay as steady as possible.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.practice_force_calibration(practice_part=3)

        if practice_part == 4:
            self.display_text_on_screen(text_str='Amazing!',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(text_str='Now that we know how to use our force.',
                                        text_str_2='We will learn now what to do in the experiment.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(text_str='Start by pressing gently until the red dot appears like we did before.',
                                        text_str_2='This time after the red dot,you will see TWO BLACK CIRCLES one after the other with a time gap between them.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(text_str='You need to tell us how much time was between the BLACK CIRCLES.',
                                        text_str_2='after the two black circles, a GREY CIRCLE will appear.',
                                        text_str_3='Start counting the time from the GREY CIRCLE.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='When you think the same amount of time has passed as between the BLACK DOTS,',
                text_str_2='RELEASE THE SENSOR COMPLETELY.',
                text_str_3='Try to keep the force as stable as possible untill you release.',
                text_str_5='press SPACE to continue')
            self.wait_for_press()

        if practice_part == 5:
            self.display_text_on_screen(text_str='Perfect!',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='We will do the same, but if your force IS NOT STABLE, the same half red circle will appear.',
                text_str_2='If you put MORE force, the UPPER half will be red.',
                text_str_3='If you put LESS force, the LOWER half will be red',
                text_str_5='press SPACE to continue')
            self.wait_for_press()

        if practice_part == 6:
            self.display_text_on_screen(text_str='Magnificant! Now for the last and easy part.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(text_str='The task is the same, but you DO NOT NEED TO PRESS THE WHOLE TIME.',
                                        text_str_2='This time, when you think the time has passed simply PRESS THE SENSOR LIKE A BUTTON.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()

        if practice_part == 7:
            self.display_text_on_screen(
                text_str='During the experiment, some trial sequences will say FORCE before they start.',
                text_str_2='This means you need to keep pressing THROUGHOUT THE TRIAL like the first thing we practiced.',
                text_str_5='press SPACE to continue')
            self.wait_for_press()
            self.display_text_on_screen(text_str='Some trial sequences will say NO FORCE before they start.',
                                        text_str_2='This means you need to USE THE SENSOR LIKE A BUTTON, like in the final part of the practice.',
                                        text_str_5='press SPACE to continue')
            self.wait_for_press()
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
            text_str='From now on, you will play with both the force conditions',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='Throughout the experiment you will have breaks in which you can relax a bit.',
            text_str_2='IMPORTANT: You cannot restart a new block of trial before 20 sec from the previous one.',
            text_str_3='After 20 secs, you can restart automatically a new trial pressing SPACE',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='You can call the experimenter in every moment during the experiment',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def start_exp_screen(self):
        self.display_text_on_screen(text_str='Ready?',
                                    text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def Does_he_want_out(self, manual=False):
        """
        Checks last pygame events to see if ESCAPE button was presses.
        if so, moves to the exit screen.
        """
        flag = True
        if manual == False:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        # create CSV
                        Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                                       index=False)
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
                        quit()
        else:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_e:
                        flag = False

            return flag

    def permanent_display(self, color=Permanent_color, size=Permanent_size):
        """
        Displays a fixation dot.
        :param color: tuple, color (default defined in the beggining of the code)
        :param size: int, size (default defined in the beggining of the code)
        :return:
        """
        pygame.event.clear()
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery), size,
                           width=1)
        pygame.display.flip()

    def stimuli_display(self, stim_nr, stim_EI=BLACK, stim_RI=LIGHT_LIGHT_GREY):
        """
        Displays the stimuli on screen.
        :param stim_nr:
        :return:
        """
        # Display the stimuli for period of time
        pygame.event.clear()
        self.permanent_display()
        # show the stimulus
        if stim_nr == 1 or stim_nr == 2:
            pygame.draw.circle(self.screen, stim_EI, (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size)
        else:
            pygame.draw.circle(self.screen, stim_RI,
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size)
        pygame.display.flip()
        if stim_nr == 1:
            self.CSV_df_local.loc[self.total_trial_num, 'stim1_ons'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim1_ons'])
        elif stim_nr == 2:
            self.CSV_df_local.loc[self.total_trial_num, 'stim2_ons'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim2_ons'])
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'stim3_ons'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim3_ons'])
            self.new_clock = pylsl.local_clock()
        self.wait_code(Stimulus_length)
        self.permanent_display()
        if stim_nr == 1:
            self.CSV_df_local.loc[self.total_trial_num, 'stim1_offs'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim1_offs'])
        elif stim_nr == 2:
            self.CSV_df_local.loc[self.total_trial_num, 'stim2_offs'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim2_offs'])
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'stim3_offs'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim3_offs'])

        '''
        #####################
        Practice definitions
        #####################
        '''

    def practice_force_calibration(self, practice_part, pr=1):

        self.permanent_display()
        pygame.event.clear()
        force_lvl = self.force_level[1]
        calibration = True
        while calibration:
            force = between_process_force_list[-1]
            force_reference_color = Ref_grad_col
            force_gradient_color = round(Screen_Col[0] - force * ((force_reference_color - Screen_Col[0]) / force_lvl))
            if force_gradient_color > force_reference_color:
                force_gradient_color = force_reference_color
            pygame.draw.circle(self.screen, BLACK,
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size)
            if force_gradient_color > High_grad_col:
                force_gradient_color = High_grad_col
            elif force_gradient_color < Low_grad_col:
                force_gradient_color = Low_grad_col

            pygame.draw.circle(self.screen, [force_gradient_color, force_gradient_color, force_gradient_color],
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size - 1)
            pygame.display.flip()
            calibration = self.Does_he_want_out(manual=True)
            if practice_part in [2, 3, 4] and force > force_lvl + 0.2:
                fixation_param = True
                pygame.draw.circle(self.screen, RED,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   fixation_size)
                pygame.display.flip()
                self.wait_code(0.2)

                if practice_part in [3, 4]:
                    fixation_param = True
                    while fixation_param:
                        force = between_process_force_list[-1]
                        if force >= force_lvl + self.force_margin_f[pr]:
                            pygame.draw.circle(self.screen, BLACK,
                                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                               stim_circle_size, width=1)
                            clip = pygame.Rect((0, 0, self.screen.get_width(), self.screen.get_height() // 2))
                            self.screen.set_clip(clip)
                            pygame.draw.circle(self.screen, RED,
                                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                               stim_circle_size)
                            self.screen.set_clip(None)
                            pygame.display.flip()
                            self.wait_code(0.2)
                            self.redo_trial = True
                            self.display_text_on_screen('Redo trial')
                            self.wait_code(1)
                            self.screen.fill(Screen_Col)
                            break

                        elif force <= force_lvl - self.force_margin_f[pr]:
                            pygame.draw.circle(self.screen, BLACK,
                                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                               stim_circle_size, width=1)
                            clip = pygame.Rect(
                                (0, self.screen_centery, self.screen.get_width(), self.screen.get_height() // 2))
                            self.screen.set_clip(clip)
                            pygame.draw.circle(self.screen, RED,
                                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                               stim_circle_size)
                            self.screen.set_clip(None)
                            pygame.display.flip()
                            self.wait_code(0.2)
                            self.redo_trial = True
                            self.display_text_on_screen('Redo trial')
                            self.wait_code(1)
                            self.screen.fill(Screen_Col)
                            break

    def force_calibration(self, force_lvl, zone, col_cal_start=RED, col_cal_end=LIGHT_LIGHT_GREY, pr=False, foreperiod=0):
        """
        :return:
        """
        self.permanent_display()
        calibration = True
        if zone == 1:
            while calibration:
                self.Does_he_want_out()
                if force_lvl == self.force_level[0]:  # NO FORCE
                    self.wait_code(0.4)
                    break
                else:  # FORCE
                    force = between_process_force_list[-1]
                    force_reference_color = Ref_grad_col
                    force_gradient_color = round(
                        Screen_Col[0] - force * ((force_reference_color - Screen_Col[0]) / force_lvl))
                    if force_gradient_color > force_reference_color:
                        force_gradient_color = force_reference_color
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                    if force_gradient_color > High_grad_col:
                        force_gradient_color = High_grad_col
                    elif force_gradient_color < Low_grad_col:
                        force_gradient_color = Low_grad_col
                    pygame.draw.circle(self.screen, [force_gradient_color, force_gradient_color, force_gradient_color],
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size - 1)
                    pygame.display.flip()
                    self.Does_he_want_out()
                    if force > force_lvl:
                        break
            # create the stimulus

            pygame.draw.circle(self.screen, col_cal_start,
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               fixation_size)
            pygame.display.flip()
            self.trigg_outlet.push_sample(['stim_cal_start_ons'])
            self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_ons'] = pylsl.local_clock()
            self.wait_code(fixation_length)  # a little bit longer than a normal stimulus
            self.permanent_display()
            pygame.display.flip()
            self.trigg_outlet.push_sample(['stim_cal_start_offs'])
            self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_offs'] = pylsl.local_clock()

        else:
            while calibration:
                self.Does_he_want_out()
                force = between_process_force_list[-1]
                if force_lvl == self.force_level[0]:  # NO FORCE
                    if force > self.force_margin_nf[pr]:
                        break
                else:
                    if force <= self.force_level[1] - self.force_margin_f[pr]:
                        break
            # create the stimulus
            pygame.draw.circle(self.screen, col_cal_end,
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size)
            pygame.display.flip()
            self.trigg_outlet.push_sample(['stim_cal_end_ons'])
            self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
            self.wait_code(Stimulus_length)
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            self.trigg_outlet.push_sample(['stim_cal_end_offs'])
            self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
            # response window
            self.wait_code(after_response_time, indicator=True, force_condition=force_lvl, pr=pr,
                           foreperiod=foreperiod)

    def wait_code(self, wait_period, force_condition=0, pr=1, indicator=False, foreperiod=False):
        response_flag = False
        timeout_end = pylsl.local_clock() + wait_period
        while pylsl.local_clock() < timeout_end:
            if pylsl.local_clock() > timeout_end:
                break
            '''
            in case it is the response of the participant, we don't want to give him a notice that the force was too low 
            and make him redo the trial.
          -  the response_flag ensures that if a drop comes after 0.5 time of the foreperiod time then it is a valid 
            response,
            and eliminates the warning and redoing of the trial.
            The response_flag is False by default. only when it is the response window, which means there is a value in 
            the foreperiod
            (foreperiod != False) this will happen.
            '''
            if foreperiod is not False:
                if pylsl.local_clock() - self.new_clock <= foreperiod + response_window:
                    print(pylsl.local_clock() - self.new_clock)
                    response_flag = True
                elif pylsl.local_clock() - self.new_clock > foreperiod + response_window:
                    print(pylsl.local_clock() - self.new_clock)
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
                    self.redo_trial = True
                    self.display_text_on_screen(text_str='TOO SLOW!',
                                                text_str_2='stay inside the response window')
                    self.wait_code(1)
                    break

            if indicator is True and force_condition == 0 and response_flag is False:
                force = between_process_force_list[-1]
                # Force trials
                if force >= self.force_level[1] + self.force_margin_f[pr]:
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    clip = pygame.Rect((0, 0, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                elif force <= self.force_level[1] - self.force_margin_f[pr]:
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    clip = pygame.Rect((0, self.screen_centery, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                # No force trials
                elif force >= self.force_level[0] + self.force_margin_nf[pr]:
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    clip = pygame.Rect((0, 0, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                elif force <= self.force_level[0] - self.force_margin_nf[pr]:
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    clip = pygame.Rect((0, self.screen_centery, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)

                self.screen.set_clip(None)
                pygame.display.flip()
                self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                self.wait_code(0.2)
                self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                self.redo_trial = True
                self.display_text_on_screen('Redo trial')
                self.wait_code(1)
                break

    def practice_task(self, condition, indicator):
        self.redo_trial = False
        trial_SOA = random.randint(1, 2)
        PreStim = 1.5
        if condition == 'force':
            force_lvl = self.force_level[1]
        else:
            force_lvl = self.force_level[0]
        Feed_back = 1
        Pr = 0
        Foreperiod = trial_SOA * 2

        self.Does_he_want_out()  # checks if ESCAPE was pressed

        # which level of force to use
        if condition == 'force':
            self.display_text_on_screen(text_str='FORCE')
            self.wait_code(0.8)
            self.display_text_on_screen(text_str='PRESS')
            self.wait_code(0.6)
        else:
            self.display_text_on_screen(text_str='NO FORCE')
            self.wait_code(0.8)

        # permanent display
        self.permanent_display()
        if not Only_visual:
            # Force calibration start
            self.force_calibration(force_lvl, 1, pr=Pr, foreperiod=Foreperiod)
        # first jitter
        self.wait_code(PreStim, force_condition=force_lvl, pr=Pr, indicator=indicator)
        if not self.redo_trial:
            self.stimuli_display(1)
            self.wait_code(trial_SOA, force_condition=force_lvl, pr=Pr, indicator=indicator)
            if not self.redo_trial:
                self.stimuli_display(2)
                # second jitter
                self.wait_code(1, force_condition=force_lvl, pr=Pr, indicator=indicator)
                if not self.redo_trial:
                    self.stimuli_display(3)
                    if not Only_visual:
                        # Force calibration end
                        self.force_calibration(force_lvl, 2, pr=Pr, foreperiod=Foreperiod)
        if self.redo_trial:
            self.redo_trial = False
            self.practice_task(condition, indicator)

    def run_trial(self, Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr):

        if Pr == 1:
            if force_lvl == self.force_level[0]:
                indicator = False
            else:
                indicator = True

        self.Does_he_want_out()  # checks if ESCAPE was pressed
        self.CSV_df_local.loc[self.total_trial_num, 'Trial_start'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['trial_start'])
        self.total_trial_num = self.total_trial_num + 1
        self.CSV_df_local.loc[self.total_trial_num, 'Trial'] = self.total_trial_num

        if Pr == 0:
            self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(0)
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(1)

        self.CSV_df_local.loc[self.total_trial_num, 'Foreperiod'] = str(Foreperiod)
        self.CSV_df_local.loc[self.total_trial_num, 'force_lvl'] = str(force_lvl)
        self.CSV_df_local.loc[self.total_trial_num, 'Feedback'] = str(Feed_back)

        # which level of force to use
        if Trial_nr == 0:
            if force_lvl == self.force_level[0]:
                self.display_text_on_screen(text_str='NO FORCE')
            else:
                self.display_text_on_screen(text_str='FORCE')

        self.wait_code(0.8)
        if force_lvl == self.force_level[1]:
            self.display_text_on_screen(text_str='PRESS')
            self.wait_code(0.6)
        # permanent display
        self.permanent_display()
        if not Only_visual:
            # Force calibration start
            self.force_calibration(force_lvl, 1, pr=Pr, foreperiod=Foreperiod)
            # first jitter
            self.wait_code(PreStim, force_condition=force_lvl, pr=Pr, indicator=indicator)
            if not self.redo_trial:
                self.stimuli_display(1)
                self.wait_code(Foreperiod, force_condition=force_lvl, pr=Pr, indicator=indicator)
                if not self.redo_trial:
                    self.stimuli_display(2)
                    # second jitter
                    self.wait_code(PreStim, force_condition=force_lvl, pr=Pr, indicator=indicator)
                    if not self.redo_trial:
                        self.stimuli_display(3)
                        if not Only_visual:
                            # Force calibration end
                            self.force_calibration(force_lvl, 2, pr=Pr, foreperiod=Foreperiod)
            if self.redo_trial:
                self.redo_trial = False
                self.trigg_outlet.push_sample(['trial_end'])
                self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
                self.CSV_df_local.loc[self.total_trial_num, 'bad_trial'] = 1
                self.run_trial(Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr)

            else:
                self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
                self.trigg_outlet.push_sample(['trial_end'])
                self.CSV_df_local.loc[self.total_trial_num, 'bad_trial'] = 0

    def practice_2(self):
        self.practice_inst(practice_part=1)
        self.practice_force_calibration(practice_part=1)
        self.practice_inst(practice_part=2)
        self.practice_force_calibration(practice_part=2)
        self.practice_inst(practice_part=3)
        self.practice_force_calibration(practice_part=3)
        self.practice_inst(practice_part=4)
        for i in range(1):
            pygame.event.clear()
            self.practice_task('force', indicator=False)
            self.Does_he_want_out()
        self.wait_for_press()

        trial_SOA = random.randint(1, 2)
        Trial_PreStim = 1.5
        Trial_feed = 1
        Practice = 1

        # # # Training with the 2 complete conditions
        self.practice_inst(practice_part=5)
        Trial_force = self.force_level[1]
        for Active_trial in range(num_task_practice):
            pygame.event.clear()
            self.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
            # self.run_trial('force', indicator=True)
            self.Does_he_want_out()

        self.practice_inst(practice_part=6)
        Trial_force = self.force_level[0]
        for Active_trial in range(num_task_practice):
            pygame.event.clear()
            self.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
            # self.run_trial('no_force', indicator=False)
            self.Does_he_want_out()
        self.practice_inst(practice_part=7)

    def MVC_collect(self):
        """
        Create the bar on the screen and collect each time the mean of the force
        """
        MVC_press = []
        t_end = pylsl.local_clock() + MVC_window
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        while pylsl.local_clock() < t_end:
            self.screen.fill(Screen_Col)
            pygame.draw.rect(self.screen, (0, 0, 0), [self.screen.get_rect().centerx - 80,
                                                      self.screen.get_rect().centery - 255,
                                                      160, 510])
            pygame.draw.rect(self.screen, (243, 188, 61), [self.screen.get_rect().centerx - 75,
                                                           self.screen.get_rect().centery - 250,
                                                           150, 500])
            force = between_process_force_list[-1]
            pygame.draw.line(self.screen, RED,
                             (self.screen.get_rect().centerx - 75, self.screen_centery + 250 - (force * 50)),
                             (self.screen.get_rect().centerx + 75, self.screen_centery + 250 - (force * 50)),
                             width=2)
            pygame.display.flip()
            force = between_process_force_list[-1]
            # Collect the force
            MVC_press.append(force)
            pygame.display.flip()
            pygame.time.delay(80)
            # Exiting if keys are pressed
            event = pygame.event.get()
            if len(event) != 0:
                if event[-1].type == pygame.KEYDOWN or event[-1].type == pygame.KEYUP:
                    if event[-1].key == pygame.K_SPACE:
                        self.trigg_outlet.push_sample(['calibration_end'])
                    if event[-1].key == pygame.K_ESCAPE:
                        pygame.display.quit()
                        pygame.quit()
                        exit()
        self.subj_MVC.append(np.mean(MVC_press))
        print(self.subj_MVC)

    def MVC_trial(self, MVC_trial_num):
        self.Does_he_want_out()
        self.MVC_CSV.loc[MVC_trial_num, 'Trial'] = MVC_trial_num
        self.display_text_on_screen(text_str='To start the trial, press space!')
        self.wait_for_press()
        self.display_text_on_screen(text_str='Ready?')
        self.wait_code(1.5)
        self.display_text_on_screen(text_str='3')
        self.wait_code(1)
        self.display_text_on_screen(text_str='2')
        self.wait_code(1)
        self.display_text_on_screen(text_str='1')
        self.wait_code(1)
        self.display_text_on_screen(text_str='PRESS!')
        self.wait_code(1)
        self.trigg_outlet.push_sample(['MVC_press_start'])
        self.MVC_collect()
        self.trigg_outlet.push_sample(['MVC_press_end'])
        # Relax period
        self.MVC_CSV.loc[MVC_trial_num, 'Press_end'] = pylsl.local_clock()
        self.display_text_on_screen(text_str='RELAX!')
        # self.wait_code(5)


if __name__ == '__main__':

    trigg_info = pylsl.stream_info('My_Markers', 'Markers', 1, 0, 'string', '1367D1')
    trigg_outlet = pylsl.stream_outlet(trigg_info)

    ''' RECORDING PROCEDURE'''
    mgr = multiprocessing.Manager()
    between_process_force_list = mgr.list()

    if not Only_visual and Ni_card is True:
        Ni_collect_process = multiprocessing.Process(target=Ni_data_collection, args=(between_process_force_list,))
    elif not Only_visual and Ni_card is False:
        Ni_collect_process = multiprocessing.Process(target=fake_data, args=(between_process_force_list,))

    if not Only_visual:
        if Display2_pc is True:
            app = App(LabRecorder_path, '', Ni_collect_process)
        else:
            app = App(LabRecorder_path, "", Ni_collect_process)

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

    ''' 
    @@@@@@@@@@@@@@@@@@@@@@@@
    EXPERIMENT START
    @@@@@@@@@@@@@@@@@@@@@@@@
    '''
    Experiment = Motor_reproduction_task()
    Experiment.trigg_outlet = trigg_outlet
    pygame.mouse.set_visible(False)

    '''
    ###############################
     ##### MVC task #######
    ###############################
    '''
    if MVC_mood is True:
        trigg_outlet.push_sample(['MVC_start'])
        MVC_trial_num = 1
        trigg_outlet.push_sample(['MVC_instr_start'])
        Experiment.MVC_instructions()
        trigg_outlet.push_sample(['MVC_instr_end'])
        for i in range(nr_MVC):
            Experiment.MVC_trial(MVC_trial_num)
            Experiment.MVC_CSV['MVC' + str(i + 1)] = Experiment.subj_MVC[i]
            MVC_trial_num += 1
        Experiment.subj_MVC = np.mean(Experiment.subj_MVC)
        Experiment.MVC_CSV['MVC_mean'] = Experiment.subj_MVC
        Experiment.MVC_CSV.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + 'MVC' + '.csv',
                                  index=False)

        trigg_outlet.push_sample(['MVC_end'])
        #  Force levels (calibrated on the subjects' MVC)
        Experiment.force_level = [0, (Experiment.subj_MVC * used_force) / 100]
        Experiment.force_margin_f = [(Experiment.subj_MVC * lim_force_low) / 100,
                                     (Experiment.subj_MVC * lim_force_high) / 100]
        Experiment.force_margin_nf = [(Experiment.subj_MVC * lim_no_force_low) / 100,
                                      (Experiment.subj_MVC * lim_no_force_high) / 100]
    else:
        #  Force levels (use standard force level)
        Experiment.force_level = [0, 2]
        Experiment.force_margin_f = [1, 1]
        Experiment.force_margin_nf = [0.5, 0.5]

    '''
    ###############################
     ##### PRACTICE #######
    ###############################
    '''
    if Practice_mood is True:
        # trigg_outlet.push_sample(['Pr_start'])
        # This is the introductory
        Experiment.practice_2()
        # The practice trials use the same main experiment's triggers
        # pool_creation()
        # Experiment.practice_inst(practice_part=6)
        # trigg_outlet.push_sample(['Pr_instr_f_start'])
        # Experiment.force_instruction_practice()
        # trigg_outlet.push_sample(['Pr_instr_f_end'])
        #     # Experiment.ready_screen()
        #
        #     for Active_Block in range(len(foreperiods_pool_PR)):
        #         for Active_trial in range(len(foreperiods_pool_PR[0])):
        #             trial_SOA = foreperiods_pool_PR[Active_Block, Active_trial]
        #             Trial_PreStim = Pre_stim_ITI_PR[Active_Block, Active_trial]
        #             Trial_force = force_pool_PR[Active_Block, Active_trial]
        #             Trial_feed = Feedback[0]
        #             Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
        #             Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
        #                                            index=False)
        #         if Active_Block == len(foreperiods_pool_PR) - 1:
        #             Experiment.display_text_on_screen(text_str='Good! You finished the practice',
        #                                               text_str_2='to continue, Press SPACE key')
        #             Experiment.wait_for_press()
        #         else:
        #             if Practice_nf is True:
        #                 Practice = 1
        #                 if Instructions is True:
        #                     trigg_outlet.push_sample(['Pr_instr_nf_start'])
        #                     Experiment.no_force_instruction_practice()
        #                     trigg_outlet.push_sample(['Pr_instr_nf_end'])
        #                 Experiment.ready_screen()
        #                 trigg_outlet.push_sample(['Pr_instr_nf_start'])
        #
        # trigg_outlet.push_sample(['Pr_end'])

    '''
    ###############################
     ##### MAIN EXPERIMENT #######
    ###############################
    '''
    pool_creation()
    Practice = 0
    if Experiment_mood is True:
        # if Instructions is True:
        Experiment.exp_instructions()
        Experiment.start_exp_screen()
        trigg_outlet.push_sample(['Exp_start'])
        Nr_curr_block = 0
        for Active_Block in range(len(foreperiods_pool)):
            for Active_trial in range(len(foreperiods_pool[0])):
                trial_SOA = foreperiods_pool[Active_Block][Active_trial]
                Trial_PreStim = Pre_stim_ITI[Active_Block][Active_trial]
                Trial_force = force_pool[Active_Block][Active_trial]
                Trial_feed = Feedback

                Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
                if not Only_visual:
                    Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                                   index=False)

            if Active_Block == len(foreperiods_pool) - 1:
                trigg_outlet.push_sample(['Exp_end'])
                Experiment.display_text_on_screen(text_str='Good! You finished the experiment',
                                                  text_str_5='to continue, Press SPACE key')
                Experiment.wait_for_press()
            else:
                trigg_outlet.push_sample(['Break_start'])
                Nr_curr_block = Nr_curr_block + 1
                Experiment.display_text_on_screen(text_str='Good! Take a break',
                                                  text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                                  text_str_4='Wait...')
                #  add a mandatory pause during the break
                Experiment.wait_code(Wait_blocks)
                Experiment.display_text_on_screen(text_str='To continue, Press SPACE key')
                Experiment.wait_for_press()
                trigg_outlet.push_sample(['Break_end'])

        Experiment.display_text_on_screen(text_str='Thanks for the participation :)',
                                          text_str_2='Call the experimenter')
        Experiment.wait_for_press()

    # To be sure that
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

    exit()
    quit()
