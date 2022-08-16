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
    EEG_module_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    impedence_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_local = r"c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2" \
                       r"\HBFS\CSV\\ "
    csv_output_DataAyelet = r"r:\Experiments\TIMECODE_WP1p3\Force_Experiments_P\data\Data_Display2\HBFS\CSV\\"
elif at_lab is True and Display2_pc is False:
    LabRecorder_path = r"c:\...\Force_experiments_P\scripts\Exp_codes\LabRec\LabRecorder_Tests.lnk"
    Keyboard_path = r"D:\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_local = r"C:\Users\lorenzog\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"
else:
    LabRecorder_path = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\scripts\Exp_codes\LabRec" \
                       r"\LabRecorder_Tests.lnk "
    csv_output_local = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\data\Local\HBFS\CSV\\"

# Choose if using force or not
Only_visual = False
Ni_card = True

if not Only_visual and Ni_card == True:
    from GUI2 import App
    # from GUI2 import App, name, number, Nr_blocks
    # from MVC import name
    # from GUI_ID import Gui_ID, name, number
    # from GUI_Tools import Gui_Tools

# Choose the modality
Practice_f = False  # False = Skip the practice
Practice_nf = False  # False = Skip the practice
Experiment_mood = True
Instructions = False  # False = skip the instructions

# Screen
Full_screen = True
WIDTH = 1400
HEIGHT = 700
size = WIDTH, HEIGHT


# # Define the static triggers
Exp_start = 1
instr_pr_force_start = 70
instr_pr_force_end = 71
pr_force_start = 72
pr_force_end = 73
instr_pr_noforce_start = 80
instr_pr_noforce_end = 81
pr_noforce_start = 82
pr_noforce_end = 83
trial_start = 5
fix_start = 100
fix_end = 101
stim1_ons = 20
stim1_offs = 21
stim2_ons = 22
stim2_offs = 23
stim3_ons = 25
stim3_offs = 26
stim_cal_start_ons = 40
stim_cal_start_offs = 41
stim_cal_end_ons = 42
stim_cal_end_offs = 43
trial_end = 6
Break_start = 50
Break_end = 51
Exp_end = 2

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
# put the input
name = input("Enter the subject name: ")
number = input("Enter the subject nr: ")
# Calibrate the force range for each subject
if not Only_visual and Ni_card is True:
    MVC_csv = pd.read_csv(csv_output_DataAyelet + 'MVC_' + str(name[0]) + '_' + str(number[0]) + '.csv')
elif Only_visual is False and Ni_card is False:
    MVC_csv = pd.read_csv(csv_output_local + 'MVC_' + str(name[0]) + '_' + str(number[0]) + '.csv')
subj_mean_exertion = np.mean(MVC_csv["mean_trial_force"])
# The force level is the 10 % of the subject's maximal exertion
force_level = [0, (subj_mean_exertion * 10) / 100]

# force_level = [0, 2.5]
# Choose if having the feedback on the response
Feedback = [1]
# Choose the jitter between the fixation and the stimulus start
jit_low = 1
jit_high = 1.5
# Choose the jitter between the fixation and the stimulus start
rep_jit_low = 2
rep_jit_high = 5
# choose the force range
# first value = margin in practice mode
# sEcond value = margin in experiment mode
force_margin_f = [1.3, 1]
force_margin_nf = [0.1, 0.1]

for n in range(2):
    if n == 0:
        ###### PRACTICE #######
        foreperiods = [2.5]
        nr_foreperiods_block = 5  # DO NOT CHANGE IT
        nr_blocks = 2  # ONLY ODD NUMBERS
    else:
        ###### REAL EXPERIMENT #######
        foreperiods = [2, 3, 4]
        nr_foreperiods_block = 4  # DO NOT CHANGE IT
        # IMPORTANT: if you uPse the block force condition, the numbers of blocks must be even number, and half of the tot nr that you want
        # IMPORTANT: if you use the block force condition, the nr_foreperiods_block must be the double of the number that you want
        nr_blocks = 2  # ONLY ODD NUMBERS

    if n == 0:
        ###### PRACTICE #######
        foreperiods_pool = np.full((1, nr_foreperiods_block), foreperiods[0])
        foreperiods_pool = np.repeat(foreperiods_pool, nr_blocks, axis=0)
        rng = np.random.default_rng()
        foreperiods_pool_PR = rng.permuted(foreperiods_pool, axis=1)
        force_pool_1 = np.full((nr_blocks // len(force_level), foreperiods_pool.shape[1]), force_level[0])
        force_pool_2 = np.full((nr_blocks // len(force_level), foreperiods_pool.shape[1]), force_level[1])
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
        force_pool_1 = np.full((nr_blocks // len(force_level), foreperiods_pool.shape[1]), force_level[0])
        force_pool_2 = np.full((nr_blocks // len(force_level), foreperiods_pool.shape[1]), force_level[1])
        force_pool = np.vstack((force_pool_1, force_pool_2))
        np.random.shuffle(force_pool)
        Pre_stim_ITI = np.full((nr_blocks, foreperiods_pool.shape[1]), 1.5)
