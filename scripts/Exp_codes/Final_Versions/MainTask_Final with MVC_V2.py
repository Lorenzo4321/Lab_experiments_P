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
import ctypes
from ctypes import windll  # for the parallel drivers


# Choose the computer
at_lab = True
Display2_pc = True
EEG_laptop = True

# Paths programs needed
if at_lab is True and Display2_pc is True:
    LabRecorder_path = r"c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\scripts\Exp_codes" \
                       r"\LabRec\LabRecorder_Disp2_HBFS.lnk "
    Keyboard_path = r"c:\Users\Disply2\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    # EEG_module_path = r"C:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.HIamp\gHIamp.exe"
    EEG_module_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\gNEEDaccess - Work\gNEEDaccess.exe"
    impedence_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_local = r"c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2" \
                       r"\HBFS\CSV\\ "
    csv_output_DataAyelet = r"r:\Experiments\TIMECODE_WP1p3\Force_Experiments_P\data\Data_Display2\HBFS\CSV\\"
elif at_lab is True and Display2_pc is False:
    LabRecorder_path = r"c:\...\Force_experiments_P\scripts\Exp_codes\LabRec\LabRecorder_Tests.lnk"
    EEG_module_path = r"C:\Users\Disply2\labstreaminglayer\Apps\g.Tec\gNEEDaccess - 0.14 - Win64\gNEEDaccess\gNEEDaccess.exe"
    Keyboard_path = r"D:\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_local = r"C:\Users\lorenzog\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"
else:
    LabRecorder_path = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\scripts\Exp_codes\LabRec" \
                       r"\LabRecorder_Tests.lnk "
    EEG_module_path = r"C:\Program Files\labstreaminglayer\Apps\g.Tec\App-g.Tec-master\gNEEDaccess-0.14-Win64\gNEEDaccess\gNEEDaccess.exe"
    impedence_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_local = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\data\Local\HBFS\CSV\\"

# Visualize only visual task
Only_visual = False
# Force recording
Ni_card = True

if Only_visual == False and Ni_card == True:
    from GUI2_Final import App, name, number
    # from GUI_ID import Gui_ID, name, number
    # from GUI_Tools import Gui_Tools

# Choose the modality
Instructions = True  # False = skip the instructions
Practice_f = True  # False = Skip the practice
Practice_nf = True  # False = Skip the practice
Experiment_mood = True
MVC_param = True   # To MVC or not to MVC, that is the question: False = skip MVC


# Screen
Full_screen = True
WIDTH = 1400
HEIGHT = 700
size = WIDTH, HEIGHT

# if EEG_laptop == True and Only_visual == False:
#     try:
#         import os  # for path manipulating functions
#
#         path_to_dll_file = 'C:/Program Files (x86)/OpenSesame/share/opensesame_plugins/parallel_port_trigger_init/inpoutx64.dll'
#         print(path_to_dll_file)
#         global io
#         io = windll.LoadLibrary(path_to_dll_file)  # loading the driver
#         port = 0xD010  # usually 0x378, may change depending on specific computer setup to 0x278 or to different values on non windows OSes
#     except Exception as e:
#         print(e)
#         raise Exception('failed to import parallel port driver', e)
#
#     def send_triggers(code):
#         try:
#             io.DlPortWritePortUchar(port, code)  # activate pins
#             # time.sleep(0.005)  # wait
#             # io.DlPortWritePortUchar(port, 0)  # deactivate pins
#         except Exception as e:
#             print(e)
#             raise Exception('failed to write to parallel port', e)
#
# else:
#     def send_triggers(code):
#         return code

s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
HOST = '127.0.0.1' # The server's hostname or IP address
PORT = 50223 # The port used by the server
s.connect((HOST, PORT))


def send_triggers(code):
    s.send(('<trigger>'+str(code)+'</trigger>').encode())

#     def send_triggers(code):
#         '''Send value as hardware trigger and LSL marker.'''
#         port.write(0xD010)
#         outlet.push_sample(code)
# else:
#     def send_triggers(code):
#         return code


# # Define the static triggers
# MVC task
MVC_start = 1
MVC_end = 2
MVC_instr_start = 3
MVC_instr_end = 4
MVC_press_start = 5
MVC_press_end = 6

# Practice
Pr_start = 11
Pr_end = 12
Pr_instr_f_start = 13
Pr_instr_f_end = 14
Pr_instr_nf_start = 15
Pr_instr_nf_end = 16

# Main task
Exp_start = 21
Exp_end = 22
trial_start = 31
trial_end = 32
fix_start = 33
stim1_ons = 34
stim1_offs = 35
stim2_ons = 36
stim2_offs = 37
stim3_ons = 38
stim3_offs = 39
stim_cal_start_ons = 40
stim_cal_start_offs = 41
stim_cal_end_ons = 42
stim_cal_end_offs = 43
Break_start = 44
Break_end = 45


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
stim_color = BLACK
Screen_Col = LIGHT_GREY
text_color = WHITE
Cal_color = LIGHT_LIGHT_GREY
# Screen_Col_response_window = DARK_DARK_DARK_GREY
stim_circle_size = 30
fixation_size = 3
fixation_color = RED  # color of fixation point.
Center = [(200, 425), (250, 425), (250, 375), (200, 375)]
# Permanent colour
Permanent_color = BLACK
Permanent_size = 30
# experiment variables:
# Stimuli parameters
Stimulus_length = 0.1
fixation_time = 0.4  # amount of time the fixation point is displayed
inter_trial_delay = 0.4  # delay between end of trial and fixation of the next trial.
after_response_time = 0.8


# Choose if having the feedback on the response
Feedback = [1]
# Choose the jitter between the fixation and the stimulus start
jit_low = 1
jit_high = 1.5
# Choose the jitter between the fixation and the stimulus start
rep_jit_low = 2
rep_jit_high = 5

#MVC
nr_MVC = 3
MVC_window = 4
MVC_threshold = 0.5         #what is the limited force to be considered a press


force_pool = []
force_pool_PR = []
foreperiods_pool_PR= []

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
            ###### PRACTICE #######
            foreperiods = [2.5]
            nr_foreperiods_block = 3  # DO NOT CHANGE IT
            nr_blocks = 2  # ONLY ODD NUMBERS
        else:
            ###### REAL EXPERIMENT #######
            foreperiods = [2, 3, 4]
            nr_foreperiods_block = 4  # DO NOT CHANGE IT
            # IMPORTANT: if you uPse the block force condition, the numbers of blocks must be even number, and half of the tot nr that you want
            # IMPORTANT: if you use the block force condition, the nr_foreperiods_block must be the double of the number that you want
            nr_blocks = 12  # ONLY ODD NUMBERS

        if n == 0:
            ###### PRACTICE #######
            foreperiods_pool = np.full((1, nr_foreperiods_block), foreperiods[0])
            foreperiods_pool = np.repeat(foreperiods_pool, nr_blocks, axis=0)
            rng = np.random.default_rng()
            foreperiods_pool_PR = rng.permuted(foreperiods_pool, axis=1)
            force_pool_1 = np.full((nr_blocks // len(Experiment.force_level), foreperiods_pool.shape[1]), Experiment.force_level[0])
            force_pool_2 = np.full((nr_blocks // len(Experiment.force_level), foreperiods_pool.shape[1]), Experiment.force_level[1])
            # if Practice_f is True and Practice_nf is False:
            #     force_pool_PR = force_pool_2
            # if Practice_f is False and Practice_nf is True:
            #     force_pool_PR = force_pool_1
            # if Practice_f is True and Practice_nf is False:
            force_pool_PR = np.vstack((force_pool_2, force_pool_1))
            Pre_stim_ITI_PR = np.full((nr_blocks, foreperiods_pool_PR.shape[1]), 1.5)
        else:
            ###### REAL EXPERIMENT #######
            foreperiod_pool_1 = np.full((1, nr_foreperiods_block), foreperiods[0])
            foreperiod_pool_2 = np.full((1, nr_foreperiods_block), foreperiods[1])
            foreperiod_pool_3 = np.full((1, nr_foreperiods_block), foreperiods[2])
            foreperiods_pool = np.hstack((foreperiod_pool_1, foreperiod_pool_2, foreperiod_pool_3))
            foreperiods_pool = np.repeat(foreperiods_pool, nr_blocks, axis=0)
            rng = np.random.default_rng()
            foreperiods_pool = rng.permuted(foreperiods_pool, axis=1)
            force_pool_1 = np.full((nr_blocks // len(Experiment.force_level), foreperiods_pool.shape[1]), Experiment.force_level[0])
            force_pool_2 = np.full((nr_blocks // len(Experiment.force_level), foreperiods_pool.shape[1]), Experiment.force_level[1])
            force_pool = np.vstack((force_pool_1, force_pool_2))
            np.random.shuffle(force_pool)
            Pre_stim_ITI = np.full((nr_blocks, foreperiods_pool.shape[1]), 1.5)



if not Only_visual and Ni_card is True:
    def Ni_data_collection(between_process_force_list):
        '''
        Acquisition of the NI card signal
        :param between_process_force_list:
        :return:
        '''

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


class Motor_reproduction_task(object):

    def __init__(self):
        pygame.init()
        pygame.mouse.set_visible(False)
        # screen parameters
        if Full_screen is False:
            self.screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.screen = pygame.display.set_mode(size, pygame.FULLSCREEN)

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
        #MVC
        self.subj_MVC = []                  #updates later
        self.force_level = False            #updates later
        self.force_margin_f = False         #updates later
        self.force_margin_nf = False        #updates later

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

    def Exp1_intro(self):
        self.display_text_on_screen(text_str='Hello and welcome to our experiment!!!',
                                    text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='To complete the experiment you will have to use different force levels.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='We will start with a small practice.',
            text_str_2='This will help you to understand how to use the force correctly throughout the experiment.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def force_instruction_practice(self):
        self.display_text_on_screen(
            text_str='In this part, before the start of each trial you will see a screen with the word FORCE.',
            text_str_2='This screen will be followed by another screen with the word PRESS.',
            text_str_3='After these screens, a static black empty circle will appear in the center of the screen.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='At this point you will must start to press the force transducer with you index finger.',
            text_str_2='Press gradually the sensor (do not put an exaggerated amount of force).',
            text_str_3='While you are pressing, you will see a colour gradient inside the empty circle changing accordingly.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='At a certain moment you will see a small red dot appearing inside the empty circle.',
            text_str_2='This means that you have reached the RIGHT AMOUNT OF FORCE.',
            text_str_3='IMPORTANT: from this moment, what you have to do is to MAINTAIN THE FORCE AS STABLE AS POSSIBLE.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='While maintaining the force, you will see two black dots appearing in sequence inside the empty circle.',
            text_str_2='these two black dots are separated by a specific interval of time.',
            text_str_3='IMPORTANT: This is the interval of time that you have to memorize.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='After the second black dot has disappeared, a third dot of a different colour (a light grey), will appear.',
            text_str_2='At this point what you have to do is to REPRODUCE THE PREVIOUS INTERVAL (between the black dots).',
            text_str_3='HOW TO DO THAT: when you think that the same amount of time is passed, release the finger from the sensor.',
            text_str_4='The removal of the finger will be indicated by the appearance of a black dot.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='IMPORTANT: the maintenance of a constant force is required!!!',
            text_str_2='Big variations in force before the right time of response (at the end of reproduction period) will determine a wrong trial.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='In case your force will be too high, you will see the half-superior part of the circle become red.',
            text_str_2='In case your force will be too low, you will see the half-inferior part of the circle become red.',
            text_str_3='In both the cases, the trial will be wrong and you will have to repeat it.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='If the instruction are clear, you can start with the first part of the practice.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def no_force_instruction_practice(self):

        self.display_text_on_screen(
            text_str='AMAZING!',
            text_str_2='Now we will pass to the second part of the practice.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='In this case you will see a screen with the word no force "NO FORCE".',
            text_str_2='Conversely from the first part, in this case you must not press the sensor from the start of the trial (rest your finger).',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='The trials will be the same of the ones you met in the previous part.',
            text_str_2='There will be the same two 2 black dots separated by an amount of time that you have to memorize.',
            text_str_3='After these, a gap time and the light grey dots (that tells you the start of the reproduction period) will appear.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='WHAT IS DIFFERENT?',
            text_str_2='in this case, when you think that the reproduction period is finished, you will have to press the the force transducer.',
            text_str_3='IMPORTANT: the force transducer is sensible enough, you do not need a big pressure!',
            text_str_4='Press it like you would press a key in the keyboard.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='As before, your response (end of the reproduction) will be marked by a black dot.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='If the instruction are clear, you can start with the second part of the practice.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def real_exp_instructions(self):
        self.display_text_on_screen(
            text_str='WONDERFUL!',
            text_str_2='Now you are ready for the real experiment!',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='In the real experiment you will play with both the force conditions',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='throughout the experiment you will have breaks after a certain amount of trials',
            text_str_2='During this period you can relax a bit',
            text_str_3='You can restart automatically a new trial pressing SPACE',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='You can call the experimenter in every moment during the experiment',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def ready_screen(self):
        self.display_text_on_screen(text_str='Ready?',
                                    text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def question_screen(self):

        self.display_text_on_screen(text_str='Was the second interval longer or shorter?',
                                    text_str_2='A = shorter                D = longer',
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
                # create CSV
                Experiment.CSV_df_local.to_csv(csv_output_DataAyelet + str(name[0]) + '_' + str(number[0]) + '.csv',
                                               index=False)
                Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                               index=False)
                # End of the experiment
                pygame.display.quit()
                pygame.quit()
                # close the stream
                if not Only_visual:
                    # close the process
                    Ni_collect_process.terminate()
                    if app.LabRecorder_var != 0:
                        s.sendall(b"stop\n")
                        os.system("taskkill /f /im LabRecorder.exe")
                    if app.Keyboard_var != 0:
                        os.system("taskkill /f /im Keyboard.exe")
                exit()
                quit()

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
                        # return cur_key
                        break
                    if event.key == pygame.K_d:
                        self.CSV_df_local.loc[self.total_trial_num, 'Time_judg'] = "Long"
                        continue_flag = False
                        pygame.event.clear()
                        # return cur_key
                        break
                    if event.key == pygame.K_a:
                        self.CSV_df_local.loc[self.total_trial_num, 'Time_judg'] = "Short"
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
                            # close the process
                            Ni_collect_process.terminate()
                            if app.LabRecorder_var != 0:
                                s.sendall(b"stop\n")
                                os.system("taskkill /f /im LabRecorder.exe")
                            if app.Keyboard_var != 0:
                                os.system("taskkill /f /im Keyboard.exe")
                        quit()

    def permanent_display(self, color=Permanent_color, size=Permanent_size):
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
        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery), size,
                           width=1)
        pygame.display.flip()

    def stimuli_display(self, stim_nr):
        '''
        Displays the stimuli on screen.
        :param color: tuple, color of stimuli
        :return:
        '''
        # Display the stimuli for period of time
        pygame.event.clear()
        self.permanent_display()
                # show the stimulus
        if stim_nr == 1 or stim_nr == 2:
            pygame.draw.circle(self.screen, BLACK, (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size)
        else:
            pygame.draw.circle(self.screen, LIGHT_LIGHT_GREY,
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size)
        pygame.display.flip()
        if stim_nr == 1:
            self.CSV_df_local.loc[self.total_trial_num, 'stim1_ons'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim1_ons'])
            send_triggers(stim1_ons)
        elif stim_nr == 2:
            self.CSV_df_local.loc[self.total_trial_num, 'stim2_ons'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim2_ons'])
            send_triggers(stim2_ons)
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'stim3_ons'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim3_ons'])
            send_triggers(stim3_ons)

        self.wait_code(Stimulus_length)

        # if stim_nr == 1 or stim_nr == 3:
        self.permanent_display()
        # else:
        #     self.screen.fill(Screen_Col)
        # pygame.display.flip()
        if stim_nr == 1:
            self.CSV_df_local.loc[self.total_trial_num, 'stim1_offs'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim1_offs'])
            send_triggers(stim1_offs)
        elif stim_nr == 2:
            self.CSV_df_local.loc[self.total_trial_num, 'stim2_offs'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim2_offs'])
            send_triggers(stim2_offs)
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'stim3_offs'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['stim3_offs'])
            send_triggers(stim3_offs)



    def force_calibration(self, force_lvl, zone, color=stim_color, col_cal_start=LIGHT_LIGHT_GREY, indicator=True,
                          pr=False, foreperiod=0):
        '''
        Shows a force calibration bar.
        Recieves data from the NI_data_collection proccess.

        Runs on a continuos loop. Everytime the loop runs and the force is in the green area,
        adds 1 to a list. If the force is outside the greeen area - clears list.
        After a set ammout of repetitions (defined in time_delay) in which the force is in the green,
        continiues automatically to next line of code.
        :param color_in_range:
        :param color_out_range:
        :param time_delay: int, number of repetitions within green area. acts as a time delay.
    :return:
        '''
        self.permanent_display()
        calibration = True
        if force_lvl == self.force_level[0]:
            while calibration:
                if zone == 1:
                    self.Does_he_want_out()
                    self.wait_code(0.4)
                    pygame.draw.circle(self.screen, col_cal_start,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       fixation_size)
                    pygame.display.flip()
                    self.trigg_outlet.push_sample(['stim_cal_start_ons'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_ons'] = pylsl.local_clock()
                    send_triggers(stim_cal_start_ons)
                    self.wait_code(Stimulus_length)
                    self.permanent_display()
                    pygame.display.flip()
                    self.trigg_outlet.push_sample(['stim_cal_start_offs'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_offs'] = pylsl.local_clock()
                    send_triggers(stim_cal_start_offs)
                    break
                else:
                    self.Does_he_want_out()
                    force = between_process_force_list[-1]
                    if force > self.force_margin_nf[pr]:  #
                        pygame.draw.circle(self.screen, col_cal_start,
                                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                           stim_circle_size)
                        pygame.display.flip()
                        self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                        self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                        send_triggers(stim_cal_end_ons)
                        self.wait_code(Stimulus_length)
                        self.screen.fill(Screen_Col)
                        pygame.display.flip()
                        self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                        self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                        send_triggers(stim_cal_end_offs)
                        # response window
                        self.wait_code(after_response_time, indicator=True, force_condition=force_lvl, pr=pr,
                                       foreperiod=foreperiod)
                        break
        else:
            while calibration:
                if zone == 1:
                    self.Does_he_want_out()
                    # force recording
                    force = between_process_force_list[-1]
                    force_reference_color = 170
                    force_gradient_color = round(
                        Screen_Col[0] - force * ((force_reference_color - Screen_Col[0]) / force_lvl))
                    if force_gradient_color > force_reference_color:
                        force_gradient_color = force_reference_color
                    pygame.draw.circle(self.screen, color,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    if force_gradient_color > 255:
                        force_gradient_color = 255
                    elif force_gradient_color < 0:
                        force_gradient_color = 0
                    pygame.draw.circle(self.screen, [force_gradient_color, force_gradient_color, force_gradient_color],
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size - 1)
                    pygame.display.flip()
                    self.Does_he_want_out()
                    if force > force_lvl:  # + force_range[0]
                        # self.wait_code(0.2)
                        pygame.draw.circle(self.screen, col_cal_start,
                                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                           fixation_size)
                        pygame.display.flip()
                        self.trigg_outlet.push_sample(['stim_cal_start_ons'])
                        self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_ons'] = pylsl.local_clock()
                        send_triggers(stim_cal_start_ons)
                        self.wait_code(Stimulus_length)
                        self.permanent_display()
                        pygame.display.flip()
                        self.trigg_outlet.push_sample(['stim_cal_start_offs'])
                        self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_offs'] = pylsl.local_clock()
                        send_triggers(stim_cal_start_offs)
                        break
                else:
                    self.Does_he_want_out()
                    force = between_process_force_list[-1]
                    if force <= self.force_level[1] - self.force_margin_f[pr]:  # and FeedB == 1
                        pygame.draw.circle(self.screen, col_cal_start,
                                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                           stim_circle_size)
                        pygame.display.flip()
                        self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                        self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                        send_triggers(stim_cal_end_ons)
                        self.screen.fill(Screen_Col)
                        pygame.display.flip()
                        self.wait_code(Stimulus_length)
                        self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                        self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                        send_triggers(stim_cal_end_offs)
                        # response window
                        self.wait_code(after_response_time, indicator=True, force_condition=force_lvl, pr=pr,
                                       foreperiod=foreperiod)
                        break

    def wait_code(self, wait_period, indicator=False, force_condition=0, pr=1, foreperiod=False):
        response_flag = False
        timeout_end = pylsl.local_clock() + wait_period
        while pylsl.local_clock() < timeout_end:
            if pylsl.local_clock() > timeout_end:
                break

            ### in case it is the response of the participant, we don't want to give him a notice that the force was too low and make him redo the trial.
            ### the response_flag ensures that if a drop comes after 0.5 time of the foreperiod time then it is a valid response,
            ### and eliminates the warning and redoing of the trial.
            ### The response_flag is False by defalut. only when it is the response window, which means there is a value in the foreperiod
            ### (foreperiod != False) this will happen.
            if foreperiod != False and abs(pylsl.local_clock() - timeout_end) >= foreperiod * 0.10:
                response_flag = True

            if indicator == True and force_condition > 0 and response_flag == False:
                force = between_process_force_list[-1]
                if force >= self.force_level[1] + self.force_margin_f[pr]:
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
                    self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                    send_triggers(stim_cal_end_ons)
                    pygame.time.delay(200)
                    self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                    send_triggers(stim_cal_end_offs)
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

                elif force <= self.force_level[1] - self.force_margin_f[pr]:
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
                    send_triggers(stim_cal_end_ons)
                    pygame.time.delay(200)
                    self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                    send_triggers(stim_cal_end_offs)
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

            if indicator == True and force_condition == 0 and response_flag == False:
                force = between_process_force_list[-1]
                if force >= self.force_level[0] + self.force_margin_nf[pr]:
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
                    self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                    send_triggers(stim_cal_end_ons)
                    pygame.time.delay(200)
                    self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                    send_triggers(stim_cal_end_offs)
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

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
                    send_triggers(stim_cal_end_ons)
                    pygame.time.delay(200)
                    self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                    send_triggers(stim_cal_end_offs)
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

    def run_trial(self, Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr):

        #  Main function collecting all the other functions useful for a trial
        self.Does_he_want_out()  # checks if ESCAPE was pressed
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
        self.CSV_df_local.loc[self.total_trial_num, 'Trial_start'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['trial_start'])
        send_triggers(trial_start)
        if not Only_visual:
            # Force calibration start
            self.force_calibration(force_lvl, 1, indicator=True, pr=Pr, foreperiod=Foreperiod)
        # first jitter
        self.wait_code(PreStim, indicator=True, force_condition=force_lvl, pr=Pr)
        if not self.redo_trial:
            self.stimuli_display(1)
            self.wait_code(trial_SOA, indicator=True, force_condition=force_lvl, pr=Pr)
            if not self.redo_trial:
                self.stimuli_display(2)
                # second jitter
                self.wait_code(PreStim, indicator=True, force_condition=force_lvl, pr=Pr)
                if not self.redo_trial:
                    self.stimuli_display(3)
                    if not Only_visual:
                        # Force calibration end
                        self.force_calibration(force_lvl, 2, indicator=True, pr=Pr, foreperiod=Foreperiod)
        if self.redo_trial:
            self.redo_trial = False
            self.trigg_outlet.push_sample(['trial_end'])
            send_triggers(trial_end)
            self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
            self.CSV_df_local.loc[self.total_trial_num, 'bad_trial'] = 1
            self.run_trial(Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr)

        else:
            self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
            send_triggers(trial_end)
            self.trigg_outlet.push_sample(['trial_end'])
            self.CSV_df_local.loc[self.total_trial_num, 'bad_trial'] = 0


    ######## mvc ##########

    def MVC_instructions(self):
        self.display_text_on_screen(
            text_str='In this part, I will calculate your maximum voluntary contraction (MVC).',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='You will a screen with the word "READY?" followed by a second screen with the word "PRESS".',
            text_str_2='When you will see the word "PRESS", what you have to do is to press AS MUCH AS YOU CAN the force transducer',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='After pressing, you will have 7 second of a relaxation, and a new trial will start.',
            text_str_2='You will perform 3 trials in total ',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='Remember, press for all the period in which the word PRESS will appear on the screen',
            text_str_5='To start the test, press SPACE')
        self.wait_for_press()

    def MVC_collect(self):
        '''
        '''
        MVC_press = []
        t_end = pylsl.local_clock() + MVC_window
        while pylsl.local_clock() < t_end:
            self.Does_he_want_out()
            force = between_process_force_list[-1]
            MVC_press.append(force)
        [x for x in MVC_press if x > MVC_threshold]
        self.subj_MVC.append(np.mean(MVC_press))
        print(self.subj_MVC)


    def MVC_trial(self,MVC_trial_num):
        self.Does_he_want_out()  # checks if ESCAPE was pressed
        self.MVC_CSV.loc[MVC_trial_num, 'Trial'] = MVC_trial_num
        self.display_text_on_screen(text_str='Ready?')
        self.wait_code(1.5)
        self.display_text_on_screen(text_str='3')
        self.wait_code(1)
        self.display_text_on_screen(text_str='2')
        self.wait_code(1)
        self.display_text_on_screen(text_str='1')
        self.wait_code(1)
        self.display_text_on_screen(text_str='PRESS!')
        self.trigg_outlet.push_sample(['MVC_press_start'])
        send_triggers(MVC_press_start)
        self.MVC_collect()
        # markers_collection('Press_end')
        self.trigg_outlet.push_sample(['MVC_press_end'])
        send_triggers(MVC_press_end)
        # Relax period
        self.MVC_CSV.loc[MVC_trial_num, 'Press_end'] = pylsl.local_clock()
        self.display_text_on_screen(text_str='RELAX!',
                                    text_str_5='Press space')
        self.wait_for_press()

    ######## mvc ##########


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
            app = App(LabRecorder_path, Keyboard_path, EEG_module_path, impedence_path, Ni_collect_process)
        else:
            app = App(LabRecorder_path, "", EEG_module_path, impedence_path, Ni_collect_process)

        app.root.mainloop()

        if app.Quit_var == 0:
            # message if EEG is not activated
            if app.EEGlab_var == 0:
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

    ###############################
    ##### MVC TASK #####
    if MVC_param is True:
        trigg_outlet.push_sample(['MVC_start'])
        send_triggers(MVC_start)
        MVC_trial_num = 1
        trigg_outlet.push_sample(['MVC_instr_start'])
        send_triggers(MVC_instr_start)
        Experiment.MVC_instructions()
        trigg_outlet.push_sample(['MVC_instr_end'])
        send_triggers(MVC_instr_end)
        for i in range(nr_MVC):
            Experiment.MVC_trial(MVC_trial_num)
            Experiment.MVC_CSV['MVC' + str(i+1)] = Experiment.subj_MVC[i]
            MVC_trial_num += 1
        Experiment.subj_MVC = np.mean(Experiment.subj_MVC)
        Experiment.MVC_CSV['MVC_mean'] = Experiment.subj_MVC
        Experiment.MVC_CSV.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) +'MVC'+ '.csv',
                                       index=False)
        Experiment.MVC_CSV.to_csv(csv_output_DataAyelet + str(name[0]) + '_' + str(number[0]) +'MVC' + '.csv',
                                       index=False)

    else:
        Experiment.subj_MVC = 6
    trigg_outlet.push_sample(['MVC_end'])
    send_triggers(MVC_end)
    #  Force levels (calibrated on the subjects' MVC)
    Experiment.force_level = [0, (Experiment.subj_MVC * 30) / 100]
    Experiment.force_margin_f = [(Experiment.subj_MVC * 15) / 100, (Experiment.subj_MVC * 10) / 100]
    Experiment.force_margin_nf = [(Experiment.subj_MVC * 5) / 100, (Experiment.subj_MVC * 5) / 100]

    ###############################
    ##### PRACTICE #####
    # The practice trials use the same main experiment's triggers
    pool_creation()
    trigg_outlet.push_sample(['Pr_start'])
    send_triggers(Pr_start)
    if Instructions is True:
        Experiment.Exp1_intro()
    if Practice_f is True:
        Practice = 1
        if Instructions is True:
            trigg_outlet.push_sample(['Pr_instr_f_start'])
            send_triggers(Pr_instr_f_start)
            Experiment.force_instruction_practice()
            trigg_outlet.push_sample(['Pr_instr_f_end'])
            send_triggers(Pr_instr_f_end)
        Experiment.ready_screen()
        for Active_Block in range(len(foreperiods_pool_PR)):
            for Active_trial in range(len(foreperiods_pool_PR[0])):
                trial_SOA = foreperiods_pool_PR[Active_Block, Active_trial]
                Trial_PreStim = Pre_stim_ITI_PR[Active_Block, Active_trial]
                Trial_force = force_pool_PR[Active_Block, Active_trial]
                Trial_feed = Feedback[0]
                Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
                Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                               index=False)
                Experiment.CSV_df_local.to_csv(csv_output_DataAyelet + str(name[0]) + '_' + str(number[0]) + '.csv',
                                               index=False)

            if Active_Block == len(foreperiods_pool_PR) - 1:
                Experiment.display_text_on_screen(text_str='Good! You finished the practice',
                                                  text_str_2='to continue, Press SPACE key')
                Experiment.wait_for_press()
            else:
                if Practice_nf is True:
                    Practice = 1
                    if Instructions is True:
                        trigg_outlet.push_sample(['Pr_instr_nf_start'])
                        send_triggers(Pr_instr_nf_start)
                        Experiment.no_force_instruction_practice()
                        trigg_outlet.push_sample(['Pr_instr_nf_end'])
                        send_triggers(Pr_instr_nf_end)
                    Experiment.ready_screen()
                    trigg_outlet.push_sample(['Pr_instr_nf_start'])
                    send_triggers(Pr_instr_nf_start)

    trigg_outlet.push_sample(['Pr_end'])
    send_triggers(Pr_end)

    ###############################
    ##### MAIN EXPERIMENT #####
    Practice = 0
    if Experiment_mood is True:
        # if Instructions is True:
        Experiment.real_exp_instructions()
        Experiment.ready_screen()
        trigg_outlet.push_sample(['Exp_start'])
        send_triggers(Exp_start)
        Nr_curr_block = 0
        for Active_Block in range(len(foreperiods_pool)):
            for Active_trial in range(len(foreperiods_pool[0])):
                trial_SOA = foreperiods_pool[Active_Block, Active_trial]
                Trial_PreStim = Pre_stim_ITI[Active_Block, Active_trial]
                Trial_force = force_pool[Active_Block, Active_trial]
                Trial_feed = Feedback[0]
                Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
                if not Only_visual:
                    Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                                   index=False)
                    Experiment.CSV_df_local.to_csv(csv_output_DataAyelet + str(name[0]) + '_' + str(number[0]) + '.csv',
                                                   index=False)

            if Active_Block == len(foreperiods_pool) - 1:
                Experiment.display_text_on_screen(text_str='Good! You finished the experiment',
                                                  text_str_5='to continue, Press SPACE key')
                Experiment.wait_for_press()
            else:
                trigg_outlet.push_sample(['Break_start'])
                send_triggers(Break_start)
                Nr_curr_block = Nr_curr_block + 1
                Experiment.display_text_on_screen(text_str='Good! Take a break',
                                                  text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                                  text_str_5='to continue, Press SPACE key')
                Experiment.wait_for_press()
                trigg_outlet.push_sample(['Break_end'])
                send_triggers(Break_end)

        Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                          text_str_2='To finish, Press SPACE key')
        Experiment.wait_for_press()

    trigg_outlet.push_sample(['Exp_end'])
    send_triggers(Exp_end)
    time.sleep(3)

    # End of the experiment
    pygame.display.quit()
    pygame.quit()
    # # close the stream
    if not Only_visual:
        # close the process
        Ni_collect_process.terminate()
        if app.LabRecorder_var != 0:
            s.sendall(b"stop\n")
            os.system("taskkill /f /im LabRecorder.exe")
        if app.Keyboard_var != 0:
            os.system("taskkill /f /im Keyboard.exe")

    exit()
    quit()
