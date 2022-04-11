# External packages
import time
from os import getcwd, system
import pygame
import random
import pandas as pd
import sys
import numpy as np
import pylsl
import socket

# Add the path in which codes and modules are
sys.path.append(getcwd() + '\\test\\')

# Experiment classes
from Classes_V2 import StimuliTask, Distributions, MarkersStream
from GUI2 import App

'''
Choose the experiment 
Possible imputs = "ButtonVsSensor" or "HBFS"
'''
which_experiment = "ButtonVsSensor"

''' Choose the computer 
Possible imputs = "ButtonVsSensor" or "HBFS"
'''
at_lab = False
EEG_pc = False

# Path needed
if at_lab is True and EEG_pc is True:
    LabRecorder_path = r"c:\Users\Disply2\labstreaminglayer\LabRecorder\LabRecorder.exe"
    Keyboard_path = r"c:\Users\Disply2\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    EEG_module_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    impedence_path = r"c:\Users\Disply2\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_local = r"c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\ButtonVsSensor\data\Data_Display2\CSV\\"
    csv_output_DataAyelet = r"r:\Experiments\TIMECODE_WP1p3\Force_Experiments_P\data\Data_Display2\ButtonVsSensor\CSV\\"
elif at_lab is True and EEG_pc is False:
    LabRecorder_path = r"D:\labstreaminglayer\LabRecorder\LabRecorder.exe"
    Keyboard_path = r"D:\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_local = r"C:\Users\lorenzog\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"
else:
    LabRecorder_path = r"c:\Program Files\labstreaminglayer\LabRecorder\LabRecorder.exe"
    EEG_module_path = ""
    impedence_path = ""
    Keyboard_path = r"c:\Program Files\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_local = r"c:\Users\loren\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"


# Choose the modality
Fix_cond_block = True  # True = condition blocked in each block; False = condition randomized in each block
Practice_mood = False  # False = Skip the practice
Instructions = False  # False = skip the instructions

# Screen
Full_screen = False
WIDTH = 1400
HEIGHT = 700
screen_size = WIDTH, HEIGHT

# Choose the composition of your experiment
foreperiods = [2]
nr_foreperiods_block = 1  # nr trials each block
nr_blocks = 2  # nr blocks (separated by breaks)

# experiment variables:
# Stimuli parameters
Stimulus_length = 0.1
disc_response_delay = 1.5
fixation_time = 1  # amount of time the fixation point is displayed
After_fixation_time = 1  # period of time between the fixation point and the first circle
inter_trial_delay = 0.5  # delay between end of trial and fixation of the next trial.
response_time = 4
after_response_time = 0.02

### Define markers
# Defining markers stream info:
name_stream = 'My_Markers'
ID = '1367D1'
channels = 1
sample_rate = 0
datatype = 'string'
streamType = 'Markers'

trigg_info = pylsl.stream_info(name_stream, streamType, channels, sample_rate, datatype, ID)
trigg_outlet = pylsl.stream_outlet(trigg_info)

### Define markers
# Defining markers stream info:
name_stream = 'My_Markers'
ID = '1367D1'
channels = 1
sample_rate = 0
datatype = 'string'
streamType = 'Markers'

trigg_info = pylsl.stream_info(name_stream, streamType, channels, sample_rate, datatype, ID)
trigg_outlet = pylsl.stream_outlet(trigg_info)


if __name__ == '__main__':

    Run_GUI = App(LabRecorder_path, Keyboard_path, EEG_module_path, impedence_path, "")
    Run_GUI.root.mainloop()
    s = socket.create_connection(("localhost", 22345))

    # Distributions generator
    Dist_gen = Distributions(foreperiods, nr_foreperiods_block, nr_blocks)

    # Experiment generator
    Experiment = StimuliTask(Full_screen, screen_size)
    Experiment.trigg_outlet = trigg_outlet

    trigg_outlet.push_sample(['Exp_start'])

    for Active_Block in range(len(Dist_gen.foreperiods_pool)):
        for Active_trial in range(len(Dist_gen.foreperiods_pool[0])):
            trial_SOA = Dist_gen.foreperiods_pool[Active_Block, Active_trial]
            trial_Pre_SOA = Dist_gen.foreperiods_pool[Active_Block, Active_trial]
            Experiment.run_trial(which_experiment, trial_SOA)
    trigg_outlet.push_sample(['Exp_end'])
    time.sleep(1)

    s.sendall(b"stop\n")
    system("taskkill /f /im LabRecorder.exe")
    system("taskkill /f /im Keyboard.exe")
    exit()
    quit()