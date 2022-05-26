# External packages
import time
import os
import pygame
import random
import pandas as pd
from sys import exit
import numpy as np
import pylsl
import socket
# Choose the computer
at_lab = False
EEG_pc = False

# Paths of other programs needed
if at_lab == True and EEG_pc == True:
    LabRecorder_path = "D:\Lorenzo and Yoel\Recording Apps\LabRecorder\LabRecorder.exe"
elif at_lab == True and EEG_pc == False:
    LabRecorder_path = "D:\LabRecorder\LabRecorder.exe"
else:
    LabRecorder_path = r"C:\Users\loren\Documents\PYTHON\Force_experiments_P\scripts\Exp_codes\LabRec\ButtonVsSensor" \
                   r"\LabRecorder.lnk"

# Choose the modality
Fix_cond_block = True  # True = condition blocked in each block; False = condition randomized in each block
Practice_mood = False  # False = Skip the practice
Instructions = False  # False = skip the instructions

# Screen
Full_screen = False
WIDTH = 100
HEIGHT = 100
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
DARK_GREY = (105, 105, 105)
DARK_DARK_GREY = (101, 101, 101)
LIGHT_BLUE = (0, 255, 255)
# Position
stim_color = BLACK
Screen_Col = DARK_DARK_GREY
stim_circle_size = 30
stim_square_size = stim_circle_size * 2
stim_triangle_size = stim_circle_size * 2
fixation_size = 3
fixation_color = RED  # color of fixation point.
Center = [(200, 425), (250, 425), (250, 375), (200, 375)]
# Choose the composition of your experiment
foreperiods = [2]
nr_foreperiods_block = 1  # nr trials each block
nr_blocks = 1  # nr blocks (separated by breaks)
# Calibration
calibrations = [2,4]
nr_of_calibration_per_trial_num = 2

# Calibration bar parameters
force_calibration_bar_width = 500  # Do not change.
force_calibration_green_time = 10  # time (NOT in sec) you have to stay on the green area
force_calibration_green_width = 0.5  # Green area range in Voltage (2 for example means +-2V arround the center, so 4 voltage range)
force_calibration_green_center = 2  # In voltage (5 is 5V and its the center of the bar)
force_calibration_reset_time = 5  # time (NOT in sec) beeing outside the green area, afterwhich the count restarts
force_calibration_trial_number = 1  # amount of trials afterwhich a calibration is done
force_calibration_delay = 200  # How much delay between the trial end and the force calibration appears.


foreperiods_pool = np.zeros((nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))
Pre_stim_ITI = np.random.uniform(0.6, 1.4, nr_blocks*len(np.repeat(foreperiods, nr_foreperiods_block)))
Pre_stim_ITI = np.resize(Pre_stim_ITI,(nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))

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
# Stimuli parameters
Stimulus_length = 0.1
disc_response_delay = 1.5
fixation_time = 1  # amount of time the fixation point is displayed
After_fixation_time = 1  # period of time between the fixation point and the first circle
inter_trial_delay = 0.5  # delay between end of trial and fixation of the next trial.
response_time = 4
after_response_time = 0.02


class StimuliTask(object):

    def __init__(self):
        pygame.init()
        if Full_screen is False:
            self.screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.screen = pygame.display.set_mode(size, pygame.FULLSCREEN)

        self.font = pygame.font.SysFont("Arial", 30)
        self.colors = {'Blue': BLUE, "Red": RED}
        self.trial_info = []
        self.total_trial_num = 0
        self.cur_key = ''
        self.trigg_outlet = ''

        # experiments parameters
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx
        # CSV file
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
        textrect.centery = self.screen.get_rect().centery + 150
        self.screen.blit(text, textrect)
        text = self.font.render(text_str_4, True, WHITE)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 250
        self.screen.blit(text, textrect)
        pygame.display.flip()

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
                time.sleep(5)
                # close the stream
                os.system("taskkill /f /im LabRecorder.exe")
                # os.system("taskkill /f /im Keyboard.exe")
                # create CSV
                name, number = str(name[0]), str(number[0])
                # Experiment.CSV_df.to_csv(csv_output_path + name + '_' + number + '.csv', index=False)
                # Experiment.CSV_df_local.to_csv(csv_output_path + name + '_' + number + 'local.csv',
                #                               index=False)
                # Quit the screen
                pygame.display.quit()
                pygame.quit()
                exit()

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

    def stimuli_display(self, color=stim_color):
        '''
        Displays the stimuli on screen.
        :param color: tuple, color of stimuli
        :return:
        '''
        # Display the stimuli for period of time
        pygame.event.clear()
        self.CSV_df_local.loc[self.total_trial_num, 'stim_ons'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['stim_ons'])

        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                           stim_circle_size)
        pygame.display.flip()
        self.wait_code(Stimulus_length)
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        self.CSV_df_local.loc[self.total_trial_num, 'stim_offs'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['stim_offs'])

    def wait_code(self, wait_period):

        timeout_end = pylsl.local_clock() + wait_period
        while pylsl.local_clock() < timeout_end:
            if pylsl.local_clock() > timeout_end:
                break

    def response_display(self):
        '''
        Displays the stimuli on screen.
        :param color: tuple, color of stimuli
        :return:
        '''
        pygame.event.clear()
        self.wait_code(response_time)
        self.CSV_df_local.loc[self.total_trial_num, 'wind_end'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['wind_end'])

    def run_trial(self, Foreperiod, trial_Pre_SOA, Pr):

        #  Main function collecting all the other functions useful for a trial
        self.Does_he_want_out()  # checks if ESCAPE was pressed
        self.total_trial_num = self.total_trial_num + 1
        if Pr == 0:
            self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(0)
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(1)

        self.CSV_df_local.loc[self.total_trial_num, 'Condition'] = 'Sensor/Button'
        self.CSV_df_local.loc[self.total_trial_num, 'Foreperiod'] = str(Foreperiod)
        self.CSV_df_local.loc[self.total_trial_num, 'Trial_start'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['trial_start'])
        # Inter trial delay
        self.wait_code(inter_trial_delay)
        # Fixation display
        self.Fixation_display()
        # Fix to stim delay
        self.wait_code(trial_Pre_SOA)
        self.stimuli_display()
        self.wait_code(trial_SOA)
        self.stimuli_display()
        # response window
        self.response_display()
        # after response window
        self.wait_code(after_response_time)
        self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['trial_end'])


if __name__ == '__main__':

    ''' 
    @@@@@@@@@@@@@@@@@@@@@@@@
    Parameters
    - Choose the subject name and number (CSV file)
    - Select the ...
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

    os.startfile(LabRecorder_path)
    s = socket.create_connection(("localhost", 22345))
    s.sendall(b"select all\n")
    s.sendall(b"filename {root:c:\\Users\\loren\\Documents\\PYTHON\\Force_experiments_P\\data\\Local\\ButtonVsSensor\\XDF\\\}"
              b" {template:%p.xdf} "
              b"{participant:Subj_name}\n")
    s.sendall(b"start\n")
    time.sleep(20)

    ''' 
    @@@@@@@@@@@@@@@@@@@@@@@@
    EXPERIMENT START
    @@@@@@@@@@@@@@@@@@@@@@@@
    '''

    Experiment = StimuliTask()
    pygame.mouse.set_visible(False)
    Experiment.trigg_outlet = trigg_outlet

    if Practice_mood is True:
        Practice = 1
    else:
        Practice = 0

    if Instructions:
        Experiment.Exp_instruction(Practice)

    for Exp_nr in range(2):

        if Exp_nr == 1:
            trigg_outlet.push_sample(['Exp1_start'])
        else:
            trigg_outlet.push_sample(['Exp2_start'])
            time.sleep(1)

        for Active_Block in range(len(foreperiods_pool)):
            for Active_trial in range(len(foreperiods_pool[0])):
                trial_SOA = foreperiods_pool[Active_Block, Active_trial]
                trial_Pre_SOA = foreperiods_pool[Active_Block, Active_trial]
                Experiment.run_trial(trial_SOA,trial_Pre_SOA, Practice)

    # if Exp_nr == 1:
    #        trigg_outlet.push_sample(['Exp1_end'])
    #        Experiment.display_text_on_screen(text_str='Good! You finished the experiment 2')
    #        time.sleep(1)
    #    else:
    #        trigg_outlet.push_sample(['Exp2_end'])
    #        Experiment.display_text_on_screen(text_str='Good! You finished the experiment 2')
    #        time.sleep(1)

    time.sleep(1)
    s.sendall(b"stop\n")
    # create CSV
    # name, number = str(name[0]), str(number[0])
    # Experiment.CSV_df_local.to_csv(csv_output_path + name + '_' + number + 'local.csv', index=False)
    exit()
    quit()