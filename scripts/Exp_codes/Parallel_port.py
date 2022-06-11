import glob
import serial
import ctypes
from ctypes import windll # for the parallel drivers
import random
import time
import numpy as np

###########################################
# open parallel comunication (EEG system) #
###########################################

try:
    import os  # for path manipulating functions
    path_to_dll_file = 'C:/Program Files (x86)/OpenSesame/share/opensesame_plugins/parallel_port_trigger_init/inpoutx64.dll'
    print(path_to_dll_file)
    global io
    io = windll.LoadLibrary(path_to_dll_file)  # loading the driver
    port = 0xD010  # usually 0x378, may change depending on specific computer setup to 0x278 or to different values on non windows OSes
except Exception as e:
    print(e)
    raise Exception('failed to import parallel port driver', e)


def sendTrigger(code):
    try:
        io.DlPortWritePortUchar(port, code)  # activate pins
        time.sleep(0.005)  # wait
        io.DlPortWritePortUchar(port, 0)  # deactivate pins
    except Exception as e:
        print(e)
        raise Exception('failed to write to parallel port', e)


sendTrigger(0)  # to reset the port to 0 (9 can be sent as verification or changed to 0)

# Define the static triggers
EXPERIMENT_START = 254
EXPERIMENT_END = 255
TRIAL_ONSET = 20
TRAINING_OFFSET = 21
BREAK_ONSET = 30
BREAK_OFFSET = 31
SHORT_RESPONSE = 40
LONG_RESPONSE = 41
INCORRECT_FEEDBACK = 50
CORRECT_FEEDBACK = 51

CODE_POS = "0"
CODE_NEG = "1"
CODE_NEU = "2"

dur_arr = [295, 355.28, 427.67, 514.62, 619.03, 744.41, 895]

stim_type_dict = {
    "POSITIVE_STIM": 4,
    "NEUTRAL_STIM": 0,
    "NEGATIVE_STIM": -2
}

stim_dur_dict = {
    dur_arr[0]: "1",
    dur_arr[1]: "2",
    dur_arr[2]: "3",
    dur_arr[3]: "4",
    dur_arr[4]: "5",
    dur_arr[5]: "6",
    dur_arr[6]: "7"
}

CODE_POS = "3"
CODE_NEU = "2"
CODE_NEG = "1"


def decide_and_send_trig(stimulus_type, duration):

    trigger_str = "1"

    if stimulus_type == stim_type_dict["POSITIVE_STIM"]:
        # stim_trig = var.POSITIVE_STIM
        trigger_str += CODE_POS

    elif stimulus_type == stim_type_dict["NEGATIVE_STIM"]:
        # stim_trig = var.NEGATIVE_STIM
        trigger_str += CODE_NEG

    elif stimulus_type == stim_type_dict["NEUTRAL_STIM"]:
        # stim_trig = var.NEGATIVE_STIM
        trigger_str += CODE_NEU

    trigger_str += stim_dur_dict[duration]

    sendTrigger(trigger_str)


sendTrigger(EXPERIMENT_START)
