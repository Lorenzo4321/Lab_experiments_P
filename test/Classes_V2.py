import pygame
import pylsl
import pandas as pd
import Parameters as par
import numpy as np
import random


class MarkersStream:

    def __init__(self, name_stream, streamType, channels, sample_rate, datatype, ID):

        self.trigg_info = pylsl.stream_info(name_stream, streamType, channels, sample_rate, datatype, ID)
        self.trigg_outlet = pylsl.stream_outlet(self.trigg_info)


class Distributions:

    def __init__(self, foreperiods, nr_foreperiods_block, nr_blocks):

        self.foreperiods_pool = np.zeros((nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))
        self.Pre_stim_ITI = np.random.uniform(0.7, 1.3, nr_blocks * len(np.repeat(foreperiods, nr_foreperiods_block)))
        self.Pre_stim_ITI = np.resize(self.Pre_stim_ITI, (nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))

    def gen_dist(self):
        if self.Fix_cond_block is True:
            for i in range(self.nr_blocks):
                random.shuffle(self.foreperiods)
                self.foreperiods_pool[i, :] = np.repeat(self.foreperiods, self.nr_foreperiods_block)
        else:
            for i in range(self.nr_blocks):
                For_block = np.repeat(self.foreperiods, self.nr_foreperiods_block)
                random.shuffle(For_block)
                self.foreperiods_pool[i, :] = For_block


class StimuliTask:

    def __init__(self, Full_screen, screen_size):
        pygame.init()
        if Full_screen is False:
            self.screen = pygame.display.set_mode(screen_size, vsync=1)
        else:
            self.screen = pygame.display.set_mode(screen_size, pygame.FULLSCREEN)

        self.font = pygame.font.SysFont("Arial", 30)
        self.colors = {'Blue': par.BLUE, "Red": par.RED}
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

        self.screen.fill(par.Screen_Col)
        pygame.display.flip()
        text = self.font.render(text_str, True, par.Instr_col)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery
        self.screen.blit(text, textrect)
        text = self.font.render(text_str_2, True, par.Instr_col)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 50
        self.screen.blit(text, textrect)
        text = self.font.render(text_str_3, True, par.Instr_col)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 150
        self.screen.blit(text, textrect)
        text = self.font.render(text_str_4, True, par.Instr_col)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 250
        self.screen.blit(text, textrect)
        pygame.display.flip()


    def Fixation_display(self, color=par.fixation_color, size=par.fixation_size):
        '''
        Displays a fixation dot.
        :param color: tuple, color (default defined in the beggining of the code)
        :param size: int, size (default defined in the beggining of the code)
        :param time: int, time of display (default defined in the beggining of the code).
        :return:
        '''
        pygame.event.clear()
        self.screen.fill(par.Screen_Col)
        pygame.display.flip()
        self.CSV_df_local.loc[self.total_trial_num, 'Fix_start'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['fix_start'])
        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery), size)
        pygame.display.flip()
        self.wait_code(par.fixation_time)
        self.screen.fill(par.Screen_Col)
        pygame.display.flip()
        self.CSV_df_local.loc[self.total_trial_num, 'Fix_end'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['fix_end'])

    def stimuli_display(self, color=par.stim_color):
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
                           par.stim_circle_size)
        pygame.display.flip()
        self.wait_code(par.Stimulus_length)
        self.screen.fill(par.Screen_Col)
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
        self.wait_code(par.response_time)
        self.CSV_df_local.loc[self.total_trial_num, 'wind_end'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['wind_end'])

    def run_trial(self, which_experiment, Foreperiod):

         if which_experiment == "ButtonVsSensor":

            #  Main function collecting all the other functions useful for a trial
            self.total_trial_num = self.total_trial_num + 1
            self.CSV_df_local.loc[self.total_trial_num, 'Condition'] = 'Sensor/Button'
            self.CSV_df_local.loc[self.total_trial_num, 'Foreperiod'] = str(Foreperiod)
            self.CSV_df_local.loc[self.total_trial_num, 'Trial_start'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['trial_start'])
            # Inter trial delay
            self.wait_code(par.inter_trial_delay)
            # Fixation display
            self.Fixation_display()
            # Fix to stim delay
            self.wait_code(par.inter_trial_delay)
            self.stimuli_display()
            self.wait_code(Foreperiod)
            self.stimuli_display()
            # response window
            self.response_display()
            # after response window
            self.wait_code(par.after_response_time)
            self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['trial_end'])

         elif which_experiment == "HBFS":

             #  Main function collecting all the other functions useful for a trial
             self.total_trial_num = self.total_trial_num + 1

             self.CSV_df_local.loc[self.total_trial_num, 'Condition'] = 'Sensor/Button'
             self.CSV_df_local.loc[self.total_trial_num, 'Foreperiod'] = str(Foreperiod)
             self.CSV_df_local.loc[self.total_trial_num, 'Trial_start'] = pylsl.local_clock()
             self.trigg_outlet.push_sample(['trial_start'])
             # Inter trial delay
             self.wait_code(par.inter_trial_delay)
             # Fixation display
             self.Fixation_display()
             # Fix to stim delay
             self.wait_code(par.inter_trial_delay)
             self.stimuli_display()
             self.wait_code(Foreperiod)
             self.stimuli_display()
             # response window
             self.response_display()
             # after response window
             self.wait_code(par.after_response_time)
             self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
             self.trigg_outlet.push_sample(['trial_end'])




