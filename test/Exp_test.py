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
from nidaqmx.constants import TerminalConfiguration
import sys
from sys import exit
import socket
import pylsl
import numpy as np
import subprocess
# experiment classes



# Choose the computer
at_lab = True
EEG_pc = True

# Choose the modality
Fix_cond_block = True  # True = condition blocked in each block; False = condition randomized in each block
Practice_mood = False  # False = Skip the practice
Instructions = True  # False = skip the instructions

# Screen
Full_screen = False
WIDTH = 1400
HEIGHT = 700
size = WIDTH, HEIGHT

sys.path.append("c:/Users/lorenzog/Documents/PYTHON/Force_experiments_P/test/Others")
from GUI2 import App, name, number
import ForceExperimentsClass

# Paths programs needed
if at_lab is True and EEG_pc is True:
    LabRecorder_path = r"c:\Users\Disply2\labstreaminglayer\LabRecorder\LabRecorder.exe"
    Keyboard_path = r"c:\Users\Disply2\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    EEG_module_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    impedence_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_path = r"c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\ButtonVsSensor\data\Data_Display2\CSV\\"
elif at_lab is True and EEG_pc is False:
    LabRecorder_path = r"D:\labstreaminglayer\LabRecorder\LabRecorder.exe"
    Keyboard_path = r"D:\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_path_MAT = r"C:\Users\lorenzog\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"
else:
    LabRecorder_path = r"c:\Users\loren\Documents\External_Repos\LabRecorder\LabRecorder.exe"
    csv_output_path_MAT = r"c:\Users\loren\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"

# Choose the composition of your experiment
foreperiods = [2]
# foreperiods = [1000, 2000, 3000]  # Foreperiods possibilities
nr_foreperiods_block = 10  # nr trials each block
nr_blocks = 7  # nr blocks (separated by breaks)

foreperiods_pool = np.zeros((nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))

if Fix_cond_block is True:
    for i in range(nr_blocks):
        random.shuffle(foreperiods)
        foreperiods_pool[i, :] = np.repeat(foreperiods, nr_foreperiods_block)
else:
    for i in range(nr_blocks):
        For_block = np.repeat(foreperiods, nr_foreperiods_block)
        random.shuffle(For_block)
        foreperiods_pool[i, :] = For_block

# experiment variables:
# Par_multiplier = 1000
# Stimuli parameters
Stimulus_length = 0.1
fixation_time = 1  # amount of time the fixation point is displayed
After_fixation_time = 1  # period of time between the fixation point and the first circle
inter_trial_delay = 0.5  # delay between end of trial and fixation of the next trial.
response_time = 2
after_response_time = 0.02
# IMPORTANT! Activate the local clock
Exp_start_time = pylsl.local_clock()
force_experiments_Class


if __name__ == '__main__':

    ''' 
    @@@@@@@@@@@@@@@@@@@@@@@@
    Create markers streams    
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

    if Instructions:
        Experiment.Exp_instruction(Practice)

    trigg_outlet.push_sample(['Exp_start'])

    for Active_Block in range(len(foreperiods_pool)):
        for Active_trial in range(len(foreperiods_pool[0])):
            trial_SOA = foreperiods_pool[Active_Block, Active_trial]
            Experiment.run_trial(trial_SOA, Practice)
        if Active_Block == len(foreperiods_pool) - 1:
            Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                              text_str_2='To finish, Press SPACE key')
            Experiment.wait_for_press()
        else:
            Experiment.display_text_on_screen(text_str='Good! Take a break',
                                              text_str_2='to continue, Press SPACE key')
            Experiment.wait_for_press()

    trigg_outlet.push_sample(['Exp_end'])
    time.sleep(5)

    # create CSV
    name, number = str(name[0]), str(number[0])
    Experiment.CSV_df_local.to_csv(csv_output_path + name + '_' + number + 'local.csv', index=False)

    # End of the experiment
    pygame.display.quit()
    pygame.quit()
    # close the stream
    s.sendall(b"stop\n")
    os.system("taskkill /f /im LabRecorder.exe")
    os.system("taskkill /f /im Keyboard.exe")
    exit()
    quit()
