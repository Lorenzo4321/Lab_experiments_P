

foreperiods_pool = np.zeros((nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))
Pre_stim_ITI = np.random.uniform(0.7, 1.3, nr_blocks*len(np.repeat(foreperiods, nr_foreperiods_block)))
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




class Motor_reproduction_task(object):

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

    def Exp_instruction(self, Pr):

        self.display_text_on_screen(text_str='Hello and welcome to our experiment!!!',
                                    text_str_3='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='In this experiment you will see a dot appearing on the screen for a certain period of time',
            text_str_2='The dot will appear in the center of the screen',
            text_str_4='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='After the dot disappeared, you will have a certain amount of time to make your response',
            text_str_2='What you must do is to REPRODUCE THE LENGTH OF THE BLACK DOT',
            text_str_3='In other words, try to press the sensor for the same amount of time you think the black dot appeared for',
            text_str_4='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='The beginning of each trial will be represented by a red dot sign appearing on the screen',
            text_str_2='Remember that you must REPRODUCE ONLY THE LENGTH OF THE BLACK DOT',
            text_str_4='To continue, press SPACE')

        if Pr == 1:
            self.wait_for_press()
            self.display_text_on_screen(text_str='We will start with a small practice',
                                        text_st_2='In this part you will receive feedback on your performance',
                                        text_str_4='To continue, press SPACE')

        self.wait_for_press()
        self.display_text_on_screen(text_str='Are you ready?',
                                    text_str_4='To continue, press SPACE')
        self.wait_for_press()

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
                        break

                    if event.key == pygame.K_ESCAPE:
                        self.cur_key = "ESC"
                        # self.Close_steps()

                        # close the stream
                        # create CSV
                        # name, number = str(name[0]), str(number[0])
                        # Experiment.CSV_df.to_csv(csv_output_path + name + '_' + number + '.csv', index=False)
                        # Experiment.CSV_df_local.to_csv(csv_output_path + name + '_' + number + 'local.csv',
                        #                               index=False)
                        continue_flag = False
                        pygame.event.clear()
                        # quit the screen
                        pygame.display.quit()
                        pygame.quit()
                        # os.system("taskkill /f /im LabRecorder.exe")
                        # os.system("taskkill /f /im Keyboard.exe")
                        quit()
                        exit()
        return self.cur_key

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

    def run_trial(self, Foreperiod, Pr):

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
        self.wait_code(inter_trial_delay)
        self.stimuli_display()
        self.wait_code(trial_SOA)
        self.stimuli_display()
        # response window
        self.response_display()
        # after response window
        self.wait_code(after_response_time)
        self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['trial_end'])


    def __init__(self, is_full_screen, screen_size, stimulus_col, screen_col, fixation_col, fixation_size):
        '''

        :param size:
        '''
        pygame.init()
        self.font = pygame.font.SysFont("Arial", 30)
        self.trial_info = []
        # screen parameters
        if is_full_screen is False:
            self.screen = pygame.display.set_mode(screen_size, vsync=1)
        else:
            self.screen = pygame.display.set_mode(screen_size, pygame.FULLSCREEN)

        self.stimulus_col = stimulus_col
        self.screen_color = screen_col
        self.fixation_col = fixation_col
        self.fixation_size = fixation_size
        # Find the center of the screen
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx
