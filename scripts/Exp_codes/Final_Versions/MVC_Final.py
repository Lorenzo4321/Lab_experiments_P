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
    csv_output_DataAyelet = r"r:\Experiments\TIMECODE_WP1p3\Force_experiments_P\data\Data_Display2\HBFS\CSV\\"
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
# Force recording
Ni_card = True

if Only_visual == False and Ni_card == True:
    from GUI2_Final import App, name, number
    # from GUI_ID import Gui_ID, name, number
    # from GUI_Tools import Gui_Tools

# Screen
Full_screen = True
WIDTH = 1400
HEIGHT = 700
size = WIDTH, HEIGHT

if EEG_laptop == True and Only_visual == False:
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


    def send_trigger(code):
        try:
            io.DlPortWritePortUchar(port, code)  # activate pins
            time.sleep(0.005)  # wait
            io.DlPortWritePortUchar(port, 0)  # deactivate pins
        except Exception as e:
            print(e)
            raise Exception('failed to write to parallel port', e)

else:
    def send_trigger(code):
        return code

# # Define the static triggers
MVC_Exp_start = 101
instr_start = 170
instr_pr_force_end = 171
Press_start = 172
Press_end = 173
Exp_end = 102

# Stimuli parameters
# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
LIGHT_GREY = (120, 120, 120)
LIGHT_LIGHT_GREY = (140, 140, 140)
DARK_GREY = (50, 50, 50)

stim_color = BLACK
text_color = WHITE
Screen_Col = LIGHT_GREY
Cal_color = LIGHT_LIGHT_GREY

nr_MVC = 3
MVC_window = 4
Stimulus_length = 0.1
fixation_time = 0.4  # amount of time the fixation point is displayed
inter_trial_delay = 0.4  # delay between end of trial and fixation of the next trial.
after_response_time = 0.8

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
        info = pylsl.stream_info('Force', 'Data', 1, 1000, 'float32')
        outlet = pylsl.stream_outlet(info)
        while True:
            fake_force = random.random()
            between_process_force_list.append(fake_force)

def markers_collection(marker):
    # Defining markers stream info:
    trigg_info = pylsl.stream_info('My_Markers', 'Markers', 1, 0, 'string', '1367D1')
    trigg_outlet = pylsl.resolve_stream(trigg_info)
    # trigg_outlet = pylsl.stream_outlet(trigg_info)
    trigg_outlet.push_sample(marker)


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

    def force_instruction_practice(self):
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

    def Does_he_want_out(self):
        '''
        Checks last pygame events to see if ESCAPE button was presses.
        if so, moves to the exit screen.
        '''
        pygame.event.clear()
        for event in pygame.event.get():
            if event.key == pygame.K_ESCAPE:
                # create CSV
                Experiment.CSV_df_local.to_csv(csv_output_DataAyelet + 'MVC'  + str(name[0]) + '_' + str(number[0]) + '.csv',
                                               index=False)
                Experiment.CSV_df_local.to_csv(csv_output_local + 'MVC' + str(name[0]) + '_' + str(number[0]) + '.csv',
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
                    if event.key == pygame.K_ESCAPE:
                        # create CSV
                        if not Only_visual:
                            Experiment.CSV_df_local.to_csv(
                                csv_output_DataAyelet + 'MVC' + str(name[0]) + '_' + str(number[0]) + '.csv',
                                index=False)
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

    def wait_code(self, wait_period):

        timeout_end = pylsl.local_clock() + wait_period
        while pylsl.local_clock() < timeout_end:
            if pylsl.local_clock() > timeout_end:
                break

    def force_exertion(self):
        '''
        '''
        force_exertion_trial = []
        t_end = pylsl.local_clock() + MVC_window
        while pylsl.local_clock() < t_end:
            self.Does_he_want_out()
            force = between_process_force_list[-1]
            force_exertion_trial.append(force)
        self.CSV_df_local.loc[self.total_trial_num, 'mean_trial_force'] = np.mean(force_exertion_trial)
        # if self.total_trial_num == nr_MVC:
        #     self.CSV_df_local.loc[self.total_trial_num, 'mean_total_force'] = self.CSV_df_local[['mean_trial_force']].mean()

    def run_trial(self):

        #  Main function collecting all the other functions useful for a trial
        self.Does_he_want_out()  # checks if ESCAPE was pressed
        self.total_trial_num = self.total_trial_num + 1
        self.CSV_df_local.loc[self.total_trial_num, 'Trial'] = self.total_trial_num
        self.display_text_on_screen(text_str='Ready?')
        self.wait_code(1.5)
        self.CSV_df_local.loc[self.total_trial_num, 'Press_start'] = pylsl.local_clock()
        # markers_collection('Press_start')
        self.trigg_outlet.push_sample(['Press_start'])
        send_trigger(Press_start)
        self.display_text_on_screen(text_str='PRESS!')
        self.force_exertion()
        # markers_collection('Press_end')
        self.trigg_outlet.push_sample(['Press_end'])
        send_trigger(Press_end)
        # Relax period
        self.CSV_df_local.loc[self.total_trial_num, 'Press_end'] = pylsl.local_clock()
        self.display_text_on_screen(text_str='RELAX!')
        self.wait_code(7)


if __name__ == '__main__':

    trigg_info = pylsl.stream_info('My_Markers', 'Markers', 1, 0, 'string', '1367D1')
    trigg_outlet = pylsl.stream_outlet(trigg_info)

    ''' RECORDING PROCEDURE'''
    mgr = multiprocessing.Manager()
    between_process_force_list = mgr.list()

    if Only_visual == False and Ni_card == True:
        Ni_collect_process = multiprocessing.Process(target=Ni_data_collection, args=(between_process_force_list,))
    elif Only_visual == False and Ni_card == False:
        Ni_collect_process = multiprocessing.Process(target=fake_data, args=(between_process_force_list,))
        # markers_collect_process = multiprocessing.Process(target=markers_collection)

    if Display2_pc is True:
        app = App(LabRecorder_path, Keyboard_path, EEG_module_path, impedence_path, Ni_collect_process)
    else:
        app = App(LabRecorder_path, "", "", "", Ni_collect_process)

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
            s = socket.create_connection(("localhost", 22345))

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

    Experiment = Motor_reproduction_task()
    pygame.mouse.set_visible(False)
    Experiment.trigg_outlet = trigg_outlet
    trigg_outlet.push_sample(['Exp_start'])
    Experiment.force_instruction_practice()
    for Active_Block in range(nr_MVC):
        Experiment.run_trial()
    # Save the CSV
    if not Only_visual and Ni_card is True:
        Experiment.CSV_df_local.to_csv(csv_output_DataAyelet + 'MVC_' + str(name[0]) + '_' + str(number[0]) + '.csv', index=False)
    if not Only_visual and Ni_card is False:
        Experiment.CSV_df_local.to_csv(csv_output_local + 'MVC_' + str(name[0]) + '_' + str(number[0]) + '.csv',index=False)

    trigg_outlet.push_sample(['Exp_end'])
    # markers_collection(['Exp_end'])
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
