
import pygame
import random
from sys import exit
import pandas as pd
import tkinter as tk
from tkinter import messagebox
import datetime
import pylsl
import time
import multiprocessing
from multiprocessing import Manager
import nidaqmx
from nidaqmx.constants import TerminalConfiguration
from GUI2 import App, name, number
from pathlib import Path

at_lab = True  # When False, uses fake data for the force calibration
EEG_pc = False # When False, I'm using the normal pc

# Paths of other programs needed
if at_lab == True and EEG_pc == True:
    LabRecorder_path = "D:\Lorenzo and Yoel\Recording Apps\LabRecorder\LabRecorder.exe"
    EEG_module_path = "D:\Lorenzo and Yoel\Recording Apps\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    impedence_path = "D:\Lorenzo and Yoel\Recording Apps\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_path = "D:\Lorenzo and Yoel\ThePress_Mode\Data\CSV\\"
elif at_lab == True and EEG_pc == False:
    LabRecorder_path = "D:\LabRecorder\LabRecorder.exe"
    # EEG_module_path = "D:\Lorenzo and Yoel\Recording Apps\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    # impedence_path = "D:\Lorenzo and Yoel\Recording Apps\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    # csv_output_path = "C:\Users\lorenzog\Documents\PYTHON\ThePress_Mode\Data\CSV\\"
else:
    LabRecorder_path = "C:\Program Files\JetBrains\PyCharm Community Edition 2020.1.1\LabStreamingLayer\LabRecorder\LabRecorder.exe"
    EEG_module_path = "C:\Program Files\JetBrains\PyCharm Community Edition 2020.1.1\LabStreamingLayer\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    impedence_path = "C:\Program Files\JetBrains\PyCharm Community Edition 2020.1.1\LabStreamingLayer\labstreaminglayer\Apps\g.Tec\g.USBamp\gUSBamp.exe"
    csv_output_path = r"C:\Users\fire-\OneDrive - rus10\#LIFE\Landau Lab\Lorenzo Project\The Press Mode\CSV\\"



# force calibration
force_calibration_bar_width = 500  # Do not change.
force_calibration_green_time = 10  # time (NOT in sec) you have to stay on the green area
force_calibration_green_width = 0.5  # Green area range in Voltage (2 for example means +-2V arround the center, so 4 voltage range)
force_calibration_green_center = 2  # In voltage (5 is 5V and its the center of the bar)
force_calibration_reset_time = 5  # time (NOT in sec) beeing outside the green area, afterwhich the count restarts
force_calibration_trial_number = 2  # amount of trials afterwhich a calibration is done
force_calibration_delay = 200  # How much delay between the trial end and the force calibration appears.



def Ni_data_collection(between_proccess_force_list):
    '''
    A function to collect data from the NI card.
    This function is run as a seperate proccess via multiproccessing.
    The function takes data from the NI card and streams it to an LSL stream called 'force'.
    Also, it streams the data to a global list to be used by the main proccess of the code.
    :param between_proccess_force_list: int, data from the NI card, between proccesses global list.
    :return:
    '''
    i = 0
    streams = pylsl.resolve_stream()
    info = pylsl.stream_info('Force', 'Data', 1, 1200, 'float32')
    outlet = pylsl.stream_outlet(info)
    with nidaqmx.Task() as task:
        task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)

        while True:
            between_proccess_force_list.append(task.read())
            sample = pylsl.vectorf([task.read()])
            outlet.push_sample(sample)
            time.sleep(0.01)



    def force_calibration(self, time_delay=force_calibration_green_time):
        '''
        Shows a force calibration bar.
        Recieves data from the NI_data_collection proccess.
        Runs on a continuos loop. Everytime the loop runs and the force is in the green area,
        adds 1 to a list. If the force is outside the greeen area - clears list.
        After a set ammout of repetitions (defined in time_delay) in which the force is in the green,
        continiues automatically to next line of code.
        :param time_delay: int, number of repetitions within green area. acts as a time delay.
        :return:
        '''
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.time.delay(500)
        pygame.event.clear()
        green_top_border = self.screen_centery + 250 - (force_calibration_green_center * 50) - (
                    force_calibration_green_width * 50)
        green_bottom_border = self.screen_centery + 250 - (force_calibration_green_center * 50) + (
                    force_calibration_green_width * 50)
        continue_flag = True
        green_zone_counter = []
        non_green_zone_counter = []
        self.trigg_outlet.push_sample(['calibration_start'])
        while continue_flag:
            self.screen.fill(DARK_GREY)
            pygame.draw.rect(self.screen, (0, 0, 0), [self.screen.get_rect().centerx - 80,
                                                      self.screen.get_rect().centery - 255,
                                                      160, 510])
            pygame.draw.rect(self.screen, (243, 188, 61), [self.screen.get_rect().centerx - 75,
                                                           self.screen.get_rect().centery - 250,
                                                           150, 500])
            pygame.draw.rect(self.screen, (61, 243, 103), [self.screen.get_rect().centerx - 75,  # Draw Green Area
                                                           green_top_border,
                                                           150, force_calibration_green_width * 100])
            force = between_proccess_force_list[-1]
            pygame.draw.line(self.screen, RED,
                             (self.screen.get_rect().centerx - 75, self.screen_centery + 250 - (force * 50)),
                             (self.screen.get_rect().centerx + 75, self.screen_centery + 250 - (force * 50)),
                             width=2)  ##change ot 250
            pygame.display.flip()
            pygame.time.delay(80)

            ###this system checks if the force was in the green zone for a period of time.
            if (self.screen_centery + 250 - (force * 50)) > green_top_border and (
                    self.screen_centery + 250 - (force * 50)) < green_bottom_border:
                green_zone_counter.append(1)
                non_green_zone_counter = []
            else:
                non_green_zone_counter.append(1)
            ###if it was in the green zone for a while, break. if it got out of the green zone, restart green zone count
            if len(green_zone_counter) >= time_delay:
                self.trigg_outlet.push_sample(['calibration_end'])
                continue_flag = False
            if len(non_green_zone_counter) >= force_calibration_reset_time:
                green_zone_counter = []

            ### Exiting if keys are pressed
            event = pygame.event.get()
            if len(event) != 0:
                if event[-1].type == pygame.KEYDOWN or event[-1].type == pygame.KEYUP:
                    if event[-1].key == pygame.K_SPACE:
                        cur_key = "SPACE"
                        self.trigg_outlet.push_sample(['calibration_end'])
                        continue_flag = False
                    if event[-1].key == pygame.K_ESCAPE:
                        continue_flag = False
                        pygame.display.quit()
                        pygame.quit()
                        exit()



    def practice_calibration(self):
        '''
        Practice of the force calibration.
        The time needed to be spent on the green area is 3 times longer, to allow practice.
        :return:
        '''
        self.display_text_on_screen(text_str='We will begin with a short calibration of force',
                                    text_str_2='to continue, press SPACE key')
        self.wait_for_press()
        pygame.time.delay(200)
        self.display_text_on_screen(text_str='Press the sensor until you are in the green area.',
                                    text_str_3='Try to stay as stable as you can whithin the green area.',
                                    text_str_4='After a set ammount of time in the green area, the screen will continue automaticly',
                                    text_str_2='to continue, press SPACE key')
        pygame.time.delay(200)
        self.wait_for_press()
        Experiment.force_calibration(force_calibration_green_time * 3)
        self.display_text_on_screen(text_str='Try to keep the force as stable as you can throught the experiment.',
                                    text_str_2='to continue, press SPACE key')
        pygame.time.delay(200)
        self.wait_for_press()
        self.display_text_on_screen(text_str=(
            'To help you stay stable, you will have a force calibration every 2 trials during the experiment.'),
                                    text_str_3='The calibration time will be shorter.',
                                    text_str_2='to continue, press SPACE key')
        pygame.time.delay(200)
        self.wait_for_press()




