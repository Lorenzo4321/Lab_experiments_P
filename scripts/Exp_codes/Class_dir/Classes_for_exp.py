import pygame


class Force_experiment_task:

    def __init__(self):
        pygame.init()
        # screen parameters
        if Full_screen is False:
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

        # experiments parameters
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx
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
                s.sendall(b"stop\n")
                # close the stream
                self.nidaqmx.Task.close()
                os.system("taskkill /f /im LabRecorder.exe")
                os.system("taskkill /f /im Keyboard.exe")
                # create CSV
                name, number = str(name[0]), str(number[0])
                # Experiment.CSV_df.to_csv(csv_output_path + name + '_' + number + '.csv', index=False)
                Experiment.CSV_df_local.to_csv(csv_output_path + name + '_' + number + 'local.csv',
                                               index=False)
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
                        s.sendall(b"stop\n")
                        # create CSV
                        name, number = str(name[0]), str(number[0])
                        # Experiment.CSV_df.to_csv(csv_output_path + name + '_' + number + '.csv', index=False)
                        Experiment.CSV_df_local.to_csv(csv_output_path + name + '_' + number + 'local.csv',
                                                       index=False)
                        continue_flag = False
                        pygame.event.clear()
                        # quit the screen
                        pygame.display.quit()
                        pygame.quit()
                        os.system("taskkill /f /im LabRecorder.exe")
                        os.system("taskkill /f /im Keyboard.exe")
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

    def stimuli_display_Long(self, trial_SOA, color=stim_color):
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
        self.wait_code(trial_SOA)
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
        self.wait_code(trial_SOA + response_time)
        self.CSV_df_local.loc[self.total_trial_num, 'wind_end'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['wind_end'])
