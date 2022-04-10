# External packages
import time
import pygame
import random
import pandas as pd
import tkinter as tk
from tkinter import messagebox
import pylsl
import multiprocessing
import nidaqmx
from nidaqmx.constants import TerminalConfiguration
from sys import exit
import socket
import subprocess

# Choose the modality
at_lab = True
EEG_pc = True

if at_lab == False and EEG_pc == False:
    from GUI1 import App, name, number
else:
    from GUI2 import App, name, number

Practice_mood = False  # False = Skip the practice
Instructions = True  # False = skip the instructions

###### Select the modality ###########
# if 1, only button block
# if 2, only sensor block
# if 3, both the blocks
Exp_Mode = 3

###### Select the first block ###########
# if 1, first block == button
# if 2, first block == sensor
# if 3, random
block_1st = 2

###### Choose between an empty or a fill interval ###########
Fill = True

# Paths programs needed
if at_lab == True and EEG_pc == True:
    LabRecorder_path = "C:\labstreaminglayer\LabRecorder\LabRecorder.exe"
    Keyboard_path = "C:\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    EEG_module_path = "C:\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    impedence_path = "C:\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_path = r"C:\Users\Disply2\Desktop\Lorenzo\Button_Vs_Sensor\CSV\\"
elif at_lab == True and EEG_pc == False:
    LabRecorder_path = "D:\labstreaminglayer\LabRecorder\LabRecorder.exe"
    Keyboard_path = "D:\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_path_MAT = r"C:\Users\lorenzog\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"
else:
    LabRecorder_path = r"c:\Users\loren\Documents\External_Repos\LabRecorder\LabRecorder.exe"
    # Button_path = "D:\labstreaminglayer\LabRecorder\LabRecorder.exe"
    csv_output_path_MAT = r"c:\Users\loren\Documents\MATLAB\My_Projects\ButtonVsSensor_MAT\CSV\\"
    # csv_output_path_R = r"C:\Users\loren\Documents\R\ButtonVsSensor_R\CSV\\"

# Screen
Full_screen = True
WIDTH = 1400
HEIGHT = 700
size = WIDTH, HEIGHT
# Stimuli Palette
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (69, 229, 33)
GREY = (167, 167, 167)
DARK_GREY = (105, 105, 105)
DARK_DARK_GREY = (101, 101, 101)
LIGHT_BLUE = (0, 255, 255)

# visuals. Play with these parameters to find the right combination
stim_color = BLACK
Screen_Col = DARK_DARK_GREY
stim_circle_size = 30
stim_square_size = stim_circle_size * 2
stim_triangle_size = stim_circle_size * 2
fixation_size = 3
fixation_color = RED  # color of fixation point.
Center = [(200, 425), (250, 425), (250, 375), (200, 375)]

'''
The interval distribution should be uniform (same nr of foreperiod for each type)
2 blocks: 1 for the button experiment and 1 for the force experiment (counterbalanced)
Create a random sequence of intervals for the experiment
'''
# Num_Of_Trials_Each_Period = 3  # Number of trials each foreperiod gets in each condition.
foreperiods = [500]  # Foreperiods possibilities
# foreperiods = [1000, 1500, 2000]  # Foreperiods possibilities
# foreperiods = [1000, 3000, 5000, 7000]  # Foreperiods possibilities
# foreperiods = [1000, 2000, 3000, 5000]  # Foreperiods possibilities

nr_foreperiods_block = 1
foreperiods_pool = foreperiods * nr_foreperiods_block
random.shuffle(foreperiods_pool)

# experiment variables: empty intervals
# Stimuli parameters
stimuli_duration = 100  # Duration of display of stimuli (milliseconds)

disc_response_delay = 1500
response_window = 3500  # in the discrimination conditions, how long the response time window is.
after_response_window = 500

# Blocks
Block = ['Button', 'Sensor']

if block_1st == 1 and Exp_Mode == 3:
    Block = ['Button', 'Sensor']
elif block_1st == 2 and Exp_Mode == 3:
    Block = ['Sensor', 'Button']
elif block_1st == 3 and Exp_Mode == 3:
    random.shuffle(Block)

fixation_time = 1000  # amount of time the fixation point is displayed
After_fixation_time = 1000  # period of time between the fixation point and the first circle
inter_trial_delay = 500  # delay between end of trial and fixation of the next trial.

'''
# force calibration
force_calibration_bar_width = 500
force_calibration_green_time = 30  # time (NOT in sec) you have to stay on the green area
force_calibration_green_width = 0.5  # Green area range in Voltage (2 for example means +-2V arround the center, so 4 voltage range)
force_calibration_green_center = 5  # In voltage (5 is 5V and its the center of the bar)
force_calibration_reset_time = 5  # time (NOT in sec) being outside the green area, after which the count restarts
force_calibration_trial_number = 2  # amount of trials after which a calibration is done
force_calibration_delay = 200
'''
## IMPORTANT! Activate the local clock
start_time = pylsl.local_clock()

# def Button_collection(between_proccess_force_list):
#     '''
#     Acquisition of the NI card signal
#     :param between_proccess_force_list:
#     :return:
#     '''
#
#     # Defining stream info:
#     name_stream = 'Keyboard'
#     ID = '01A04366'
#     channels = 1
#     sample_rate = 1000
#     datatype = 'double64'
#     streamType = 'Markers'
#
#     info_Button = pylsl.stream_info(name_stream, streamType, channels, sample_rate, datatype, ID)
#     force_outlet = pylsl.stream_outlet(info_Button)
#
#     with task as task:
#         task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
#         while True:
#             between_proccess_force_list.append(task.read())
#             sample = pylsl.vectorf([task.read()])
# #            elapsed_time = pylsl.local_clock() - start_time
#             elapsed_time = pylsl.local_clock()
#             force_outlet.push_chunk(sample, elapsed_time)



def Ni_data_collection(between_proccess_force_list):
    '''
    Acquisition of the NI card signal
    :param between_proccess_force_list:
    :return:
    '''

    # Defining stream info:
    name_stream = 'Force'
    ID = '01A04310'
    channels = 1
    sample_rate = 1000
    datatype = 'double64'
    streamType = 'EEG'

    info_force = pylsl.stream_info(name_stream, streamType, channels, sample_rate, datatype, ID)
    force_outlet = pylsl.stream_outlet(info_force)

    with nidaqmx.Task() as task:
        task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)

        while True:
            between_proccess_force_list.append(task.read())
            sample = pylsl.vectorf([task.read()])
#            elapsed_time = pylsl.local_clock() - start_time
            elapsed_time = pylsl.local_clock()
            force_outlet.push_chunk(sample, elapsed_time)

class SimpleDecisionTask(object):

    def __init__(self):
        pygame.init()
        # screen parameters
        if Full_screen == False:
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

        ## experiments parameters ##
        # self.practice_trial_number = 0
        self.disc_response_delay = disc_response_delay
        self.stimuli_duration = stimuli_duration
        #   self.response_window = response_window
        self.after_response_window = after_response_window
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx
        ## store wrong trials
        ## CSV file


        self.CSV_df = pd.DataFrame(
            columns=['Practice', 'Condition', 'Trial_start', 'Foreperiod', 'Catch', 'Fix_start', 'Fix_end',
                     'stim_ons', 'Key_press_start', 'Key_press_end', 'Trial_end'])

        self.CSV_df_local = pd.DataFrame(
            columns=['Practice', 'Condition', 'Trial_start', 'Foreperiod', 'Catch', 'Fix_start', 'Fix_end',
                     'stim_ons', 'Key_press_start', 'Key_press_end', 'Trial_end'])


    def display_text_on_screen(self, text_str='', text_str_2='', text_str_3='', text_str_4=''):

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
        textrect.centery = self.screen.get_rect().centery + 50
        self.screen.blit(text, textrect)
        text = self.font.render(text_str_3, True, WHITE)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 250
        self.screen.blit(text, textrect)
        text = self.font.render(text_str_4, True, WHITE)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery
        self.screen.blit(text, textrect)
        pygame.display.flip()

    def Exp_instruction(self, Pr, curr_Block, Block_nr):

        if Block_nr == 1:

            self.display_text_on_screen(text_str='Welcome to our experiment!!!',
                                        text_str_3='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(text_str='In this experiment you will see dots appearing on the screen',
                                        text_str_2='You will see two dots separated by an interval of time',
                                        text_str_3='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(text_str='The dots will appear in the center of the screen',
                                        text_str_2='What you must do is to reproduce the time interval between the two stimuli',
                                        text_str_3='To continue, press SPACE')

        else:

            self.wait_for_press()
            self.display_text_on_screen(text_str='Now we will start with the second part of the experiment',
                                        text_str_3='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='Also in this part you will see two dots appearing on the screen separated by an interval of time',
                text_str_2='As before, what you must do is to reproduce the time interval between the two stimuli',
                text_str_3='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='As before, you must wait for the end of the 2nd stimulus, before starting with the reproduction',
                text_str_3='To continue, press SPACE')

        if curr_Block == 'Button':
            self.instructions_button()
        else:
            self.instructions_sensor()

        if Pr == 1:
            self.wait_for_press()
            self.display_text_on_screen(text_str='We will start with a small practice',
                                        text_st_2='In this part you will receive feedback on your performance',
                                        text_str_3='To continue, press SPACE')

        self.wait_for_press()
        self.display_text_on_screen(text_str='Are you ready?',
                                    text_str_2='To continue, press SPACE')
        self.wait_for_press()

    def instructions_button(self):

        self.wait_for_press()
        self.display_text_on_screen(
            text_str='You must reproduce the time pressing and releasing the key M on the keyboard.',
            text_str_2='Do not press any key before the end of the reference interval (the two black dots)',
            text_str_3='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='You must reproduce the time period before the end of the trial (you have time to do it!).',
            text_str_2='To continue, press SPACE')

    def instructions_sensor(self):

        self.wait_for_press()
        self.display_text_on_screen(text_str='You must reproduce the time pressing and releasing the force sensor',
                                    text_str_2='Do not press the sensor before the end of the reference interval',
                                    text_str_3='To continue, press SPACE')

        self.wait_for_press()
        self.display_text_on_screen(
            text_str='You must reproduce the time period before the end of the trial (you have time to do it!).',
            text_str_2='To continue, press SPACE')

    def Does_he_want_out(self):
        '''
        Checks last pygame events to see if ESCAPE button was presses.
        if so, moves to the exit screen.
        '''
        pygame.event.clear()
        for event in pygame.event.get():
            if event.key == pygame.K_ESCAPE:
                self.cur_key = "ESC"
                # close the stream
                s.sendall(b"stop\n")
                # close the stream
                nidaqmx.Task.close()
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

                    if event.key == pygame.K_ESCAPE:
                        self.cur_key = "ESC"
                        # close the stream
                        s.sendall(b"stop\n")
                        # quit the screen
                        pygame.display.quit()
                        pygame.quit()
                        exit()
                        continue_flag = False
                        pygame.event.clear()
        return self.cur_key

    def Response_Keys(self, K_press):
        '''
        We only use one key (== one hand)
        Collect the pressing time and the release time
        accept
        '''
        pygame.event.clear()
        while K_press == None:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
       #             self.CSV_df.loc[self.total_trial_num, 'Key_press_start'] = pd.Timestamp.now()
                    self.CSV_df_local.loc[self.total_trial_num, 'Key_press_start'] = pylsl.local_clock()
                    K_press = None

                elif event.type == pygame.KEYUP and event.key == pygame.K_m:
       #             self.CSV_df.loc[self.total_trial_num, 'Key_press_end'] = pd.Timestamp.now()
                    self.CSV_df_local.loc[self.total_trial_num, 'Key_press_end'] = pylsl.local_clock()
                    K_press = 1

    def anticipate_response(self, K_press):
        '''
        We only use one key (== one hand)
        Collect the pressing time and the release time
        accept
        '''
        pygame.event.clear()
        while K_press == None:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
                    self.wait_for_press()
                    self.display_text_on_screen(
                        text_str='ATTENTION! You pressed too fast',
                        text_str_2='Wait until the second stimulus is gone')

    def Fixation_display(self, curr_Block, color=fixation_color, size=fixation_size):

        '''
        Displays a fixation dot.
        :param color: tuple, color (default defined in the beggining of the code)
        :param size: int, size (default defined in the beggining of the code)
        :param time: int, time of display (default defined in the beggining of the code).
        :return:
        '''
        self.screen.fill(Screen_Col)
        pygame.display.flip()
   #     self.CSV_df.loc[self.total_trial_num, 'Fix_start'] = pd.Timestamp.now()
        self.CSV_df_local.loc[self.total_trial_num, 'Fix_start'] = pylsl.local_clock()

        # if curr_Block == 'Sensor':
        self.trigg_outlet.push_sample(['fix_start'])

        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery), size)
        pygame.display.flip()
        pygame.time.delay(fixation_time)
        self.screen.fill(Screen_Col)
        pygame.display.flip()
  #      self.CSV_df.loc[self.total_trial_num, 'Fix_end'] = pd.Timestamp.now()
        self.CSV_df_local.loc[self.total_trial_num, 'Fix_end'] = pylsl.local_clock()

        # if curr_Block == 'Sensor':
        self.trigg_outlet.push_sample(['fix_end'])

    def stimuli_display_Long(self, curr_Block, For, color=stim_color):
        '''
        Displays the stimuli on screen.
        :param color: tuple, color of stimuli
        :return:
        '''
        # Display the stimuli for period of time

 #       self.CSV_df.loc[self.total_trial_num, 'stim_ons'] = pd.Timestamp.now()
        self.CSV_df_local.loc[self.total_trial_num, 'stim_ons'] = pylsl.local_clock()
        # if curr_Block == 'Sensor':
        self.trigg_outlet.push_sample(['stim_ons'])

        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                           stim_circle_size)
        pygame.display.flip()
        pygame.time.delay(For)
        self.screen.fill(Screen_Col)
        pygame.display.flip()

        # if curr_Block == 'Sensor':
        self.trigg_outlet.push_sample(['stim_offs'])
#        self.CSV_df.loc[self.total_trial_num, 'stim_offs'] = pd.Timestamp.now()
        self.CSV_df_local.loc[self.total_trial_num, 'stim_offs'] = pylsl.local_clock()

    def response_display(self, curr_Block, For):
        '''
        Displays the stimuli on screen.
        :param color: tuple, color of stimuli
        :return:
        '''

        start_response = None
        if curr_Block == 'Button':
            self.Response_Keys(start_response)
            pygame.time.delay(self.after_response_window)
        else:
            pygame.time.delay(For + 3000)

        self.trigg_outlet.push_sample(['response_window_end']) #= pylsl.local_clock()
   #     self.CSV_df.loc[self.total_trial_num, 'response_window_end'] = pd.Timestamp.now()
        self.CSV_df_local.loc[self.total_trial_num, 'response_window_end'] = pylsl.local_clock()

    def run_trial(self, trial_ISI, Pr, curr_Block):

        #  Main function collecting all the other functions useful for a trial
        pygame.event.clear()
        self.Does_he_want_out()  # checks if ESCAPE was pressed
        self.total_trial_num = self.total_trial_num + 1

        if Pr == 0:
            self.CSV_df.loc[self.total_trial_num, 'Practice'] = str(0)
        else:
            self.CSV_df.loc[self.total_trial_num, 'Practice'] = str(1)

#        self.CSV_df.loc[self.total_trial_num, 'Condition'] = curr_Block
        self.CSV_df_local.loc[self.total_trial_num, 'Condition'] = curr_Block
 #       self.CSV_df.loc[self.total_trial_num, 'Foreperiod'] = str(trial_ISI)
        self.CSV_df_local.loc[self.total_trial_num, 'Foreperiod'] = str(trial_ISI)
  #      self.CSV_df.loc[self.total_trial_num, 'Trial_start'] = pd.Timestamp.now()
        self.CSV_df_local.loc[self.total_trial_num, 'Trial_start'] = pylsl.local_clock()

        pygame.time.delay(inter_trial_delay)

        if not Fill:
            self.Fixation_display(curr_Block)
            pygame.time.delay(After_fixation_time)
            # Shows the first stimulus
            self.stimuli_display(1, curr_Block)
            # ISIs
            pygame.time.delay(trial_ISI)
            # Shows the second stimulus
            self.stimuli_display(2, curr_Block)

        else:
            self.Fixation_display(curr_Block)
            pygame.time.delay(After_fixation_time)
            self.stimuli_display_Long(curr_Block, trial_ISI)

        # response window
        self.response_display(curr_Block, trial_ISI)
        # after response window
        pygame.time.delay(200)
   #     self.CSV_df.loc[self.total_trial_num, 'Trial_end'] = pd.Timestamp.now()
        self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
        # if curr_Block == 'Sensor':
        self.trigg_outlet.push_sample(['trial_end'])


if __name__ == '__main__':

    ''' 
    @@@@@@@@@@@@@@@@@@@@@@@@
    EXPERIMENT START
    @@@@@@@@@@@@@@@@@@@@@@@@
    '''
    if at_lab == False:

        app = App(LabRecorder_path, "")
        app.root.mainloop()
        # message if LabRecorder not activated
        if app.LabRecorder_var == 0:
            root2 = tk.Tk()
            root2.withdraw()
            result = tk.messagebox.askokcancel(title=None,
                                               message='LabRecorder not active. \n Do you wish to proceed?', )
            if result == False:
                quit()

    else:
        # Defining markers stream info:
        name_stream = 'My_Markers'
        ID = '1367D1'
        channels = 1
        sample_rate = 0
        datatype = 'string'
        streamType = 'Markers'

        trigg_info = pylsl.stream_info(name_stream, streamType, channels, sample_rate, datatype, ID)
        trigg_outlet = pylsl.stream_outlet(trigg_info)

        mgr = multiprocessing.Manager()
        between_process_force_list = mgr.list()
        Ni_collect_process = multiprocessing.Process(target=Ni_data_collection, args=(between_process_force_list,))

        # Ni_collect_process = multiprocessing.Process(target=Ni_data_collection,
#                                                     args=(between_process_force_list,)).pid

        if at_lab is True and EEG_pc is True:
            app = App(LabRecorder_path, Keyboard_path, EEG_module_path, impedence_path, Ni_collect_process)
        elif at_lab is True and EEG_pc is False:
            app = App(LabRecorder_path, Keyboard_path,"", "", Ni_collect_process)
        else:
            app = App(LabRecorder_path, Keyboard_path, EEG_module_path, impedence_path, Ni_collect_process)

        app.root.mainloop()

        ## use the socket function to interact with the lsl
        s = socket.create_connection(("localhost", 22345))

    if app.Quit_var == 0:

        # message if EEG is not activated
        if app.EEG_var == 0:
            root2 = tk.Tk()
            root2.withdraw()
            result = tk.messagebox.askokcancel(title=None,
                                               message='No EEG Signal. \nWould you like to proceed?', )
            if result == False:
                quit()

        if app.Ni_var == 0:
            root2 = tk.Tk()
            root2.withdraw()
            result = tk.messagebox.askokcancel(title=None,
                                               message='No Ni Card Signal. \nWould you like to proceed?', )
            if result == False:
                quit()

        # message if LabRecorder not activated
        if app.LabRecorder_var == 0:
            root2 = tk.Tk()
            root2.withdraw()
            result = tk.messagebox.askokcancel(title=None,
                                               message='LabRecorder not active. \n Do you wish to proceed?', )
            if result == False:
                quit()
    else:
        quit()

    ''' 
    @@@@@@@@@@@@@@@@@@@@@@@@
    EXPERIMENT START
    @@@@@@@@@@@@@@@@@@@@@@@@
    '''

    Experiment = SimpleDecisionTask()
    pygame.mouse.set_visible(False)

    if Exp_Mode == 1:
        Nr_of_blocks = 1
        Active_Block = Block[1]
    elif Exp_Mode == 2:
        Nr_of_blocks = 1
        Active_Block = Block[2]
        Experiment.trigg_outlet = trigg_outlet
    else:
        Nr_of_blocks = 2
        Active_Block = Block
        Experiment.trigg_outlet = trigg_outlet

        ''' 
        @@@@@@@@@@@@
        Block and trial loop
        @@@@@@@@@@@@
        '''
    Block_nr = 0

    for curr_Block in Active_Block:

        Block_nr = Block_nr + 1

        if Practice_mood == True:
            Practice = 1
        else:
            Practice = 0

        if Instructions:
            Experiment.Exp_instruction(Practice, curr_Block, Block_nr)

        # if curr_Block == 'Sensor':
        trigg_outlet.push_sample(['block_start'])

        for trial in foreperiods_pool:
            Experiment.run_trial(trial, Practice, curr_Block)

        # if curr_Block == 'Sensor':
        trigg_outlet.push_sample(['block_end'])
        time.sleep(3)

        if Block_nr == 1 and Nr_of_blocks == 1:
            break
        elif Block_nr == 1 and Nr_of_blocks == 2:
            Experiment.display_text_on_screen(text_str='Good! You have reached 50%',
                                              text_str_2='to continue, Press SPACE key')
            s.sendall(b"stop\n")
            # create CSV
            if at_lab == False:
                '''
                Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                                  text_str_2='To finish, Press SPACE key')
                Experiment.wait_for_press() 
                Experiment.CSV_df.to_csv(csv_output_path + USER_INP + '.csv', index=False)
                '''
                Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                                  text_str_2='To finish, Press SPACE key')
                Experiment.wait_for_press()
                name, number = str(name[0]), str(number[0])
                Experiment.CSV_df.to_csv(csv_output_path_MAT + name + '_' + number + '.csv', index=False)
                Experiment.CSV_df_local.to_csv(csv_output_path_MAT + name + '_' + number + 'local.csv', index=False)
                # Experiment.CSV_df.to_csv(csv_output_path_R + name + '_' + number + '.csv', index=False)

            else:
                Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                                  text_str_2='To finish, Press SPACE key')
                Experiment.wait_for_press()
                name, number = str(name[0]), str(number[0])
                Experiment.CSV_df.to_csv(csv_output_path_MAT + name + '_' + number + '.csv', index=False)
                Experiment.CSV_df_local.to_csv(csv_output_path_MAT + name + '_' + number + 'local.csv', index=False)
                # Experiment.CSV_df.to_csv(csv_output_path_R + name + '_' + number + '.csv', index=False)
            time.sleep(3)
            subprocess.call("taskkill /f /im Keyboard.exe", shell=True)
            subprocess.call("taskkill /f /im LabRecorder.exe", shell=True)

    '''
    @@@@@@@@@@@@@
    Close automatically the lsl streams
    @@@@@@@@@@@@
    '''

    # create CSV
    if at_lab == False:
        '''
        Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                          text_str_2='To finish, Press SPACE key')
        Experiment.wait_for_press() 
        Experiment.CSV_df.to_csv(csv_output_path + USER_INP + '.csv', index=False)
        '''
        Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                          text_str_2='To finish, Press SPACE key')
        Experiment.wait_for_press()
        name, number = str(name[0]), str(number[0])
        Experiment.CSV_df.to_csv(csv_output_path_MAT + name + '_' + number + '.csv', index=False)
        Experiment.CSV_df_local.to_csv(csv_output_path_MAT + name + '_' + number + 'local.csv', index=False)
        # Experiment.CSV_df.to_csv(csv_output_path_R + name + '_' + number + '.csv', index=False)

    else:
        Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                          text_str_2='To finish, Press SPACE key')
        Experiment.wait_for_press()
        name, number = str(name[0]), str(number[0])
        Experiment.CSV_df.to_csv(csv_output_path + name + '_' + number + '.csv', index=False)
        Experiment.CSV_df_local.to_csv(csv_output_path + name + '_' + number + 'local.csv', index=False)
        # Experiment.CSV_df.to_csv(csv_output_path_R + name + '_' + number + '.csv', index=False)

        # Close automatically lab recorder

        # End of the experiment
        pygame.display.quit()
        pygame.quit()
        # close the stream
        # s.sendall(b"stop\n")
        exit()
        quit()
