import pygame
import pylsl
import os
import force_acquisition


# Paths programs needed
if Display2_pc is True:
    LabRecorder_path = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\scripts\Exp_codes" \
                       r"\LabRec\LabRecorder_Disp2_HBFS.lnk "
    Keyboard_path = r"c:\Users\owner\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_local = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2" \
                       r"\HBFS\CSV\\ "
else:
    LabRecorder_path = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\scripts\Exp_codes\LabRec" \
                       r"\LabRecorder_Tests.lnk "
    csv_output_local = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\data\Local\HBFS\CSV\\"

from force_acquisition import ni_collect_process

# =====================
# === parameters ===
# =====================
# Stimuli parameters
# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (69, 229, 33)
GREY = (167, 167, 167)
LIGHT_GREY = (120, 120, 120)
LIGHT_LIGHT_GREY = (140, 140, 140)
DARK_GREY = (50, 50, 50)
LIGHT_BLUE = (0, 255, 255)

# visual stimulus
stim_color = BLACK
Screen_Col = LIGHT_GREY
text_color = WHITE
Cal_color = LIGHT_LIGHT_GREY
stim_circle_size = 30
fixation_size = 3
fixation_color = RED  # color of fixation point.
Center = [(200, 425), (250, 425), (250, 375), (200, 375)]
# Permanent circle on the screen
Permanent_color = BLACK
Permanent_size = 30
# Stimuli parameters
Stimulus_length = 0.1  # length of the stimulus in seconds
fixation_time = 0.4  # amount of time the fixation point is displayed
inter_trial_delay = 0.4  # delay between end of trial and fixation of the next trial.
after_response_time = 1  # Time delay after the response (IMPORTANT FOR EEG ANALYSIS).

# Choose if having the feedback on the response (the same as the 3rd stimulus)
Feedback = [1]

CSV_df_local = []


class Task_functions():

    # def __init__(self, Full_screen = False, WIDTH = 1400, HEIGHT = 700):
    #     self.Full_screen = Full_screen
    #     self.size = WIDTH, HEIGHT

    def screen(self):
        if self.Full_screen is False:
            self.py_screen = pygame.display.set_mode(self.size, vsync=1)
        else:
            self.py_screen = pygame.display.set_mode(self.size, pygame.FULLSCREEN)
        # screen center
        self.screen_centery = self.py_screen.get_rect().centery
        self.screen_centerx = self.py_screen.get_rect().centerx
        # font
        self.font = pygame.font.SysFont("Arial", 30)

    def Does_he_want_out(self):
        '''
        Checks last pygame events to see if ESCAPE button was presses.
        if so, moves to the exit screen.
        '''
        pygame.event.clear()
        for event in pygame.event.get():
            if event.key == pygame.K_ESCAPE:
                # create CSV
                CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                    index=False)
                force_acquisition.CSV_df_triggers.to_csv(
                    csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                    index=False)
                self.quit_exp()

    def quit_exp(self):
        # End of the experiment
        pygame.display.quit()
        pygame.quit()
        # close the stream
        if not Only_visual and not Display2_pc:
            if not Only_visual:
                if not Display2_pc:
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
                    if event.key == pygame.K_d:
                        continue_flag = False
                        pygame.event.clear()
                        # return cur_key
                        break
                    if event.key == pygame.K_a:
                        continue_flag = False
                        pygame.event.clear()
                        # return cur_key
                        break
                    if event.key == pygame.K_ESCAPE:
                        Does_he_want_out()

    def display_text_on_screen(self, text_str='', text_str_2='', text_str_3='', text_str_4='', text_str_5=''):
        self.py_screen.fill(Screen_Col)
        pygame.display.flip()

        text = self.font.render(text_str, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery - 50
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_2, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_3, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 50
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_4, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 100
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_5, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 150
        self.screen.blit(text, textrect)

        pygame.display.flip()

class Motor_reproduction_task():

    def permanent_display(self, color=Permanent_color, size=Permanent_size):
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
        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery), size,
                           width=1)
        pygame.display.flip()

    def stimuli_display(self, stim_nr):
        '''
        Displays the stimuli on screen.
        :param color: tuple, color of stimuli
        :return:
        '''
        # Display the stimuli for period of time
        pygame.event.clear()
        self.permanent_display()
        # show the stimulus
        if stim_nr == 1 or stim_nr == 2:
            pygame.draw.circle(self.screen, BLACK, (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size)
        else:
            pygame.draw.circle(self.screen, LIGHT_LIGHT_GREY,
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size)
        pygame.display.flip()
        if stim_nr == 1:
            force_acquisition.trigg_collection('stim1_ons')
        elif stim_nr == 2:
            force_acquisition.trigg_collection('stim2_ons')
        else:
            force_acquisition.trigg_collection('stim3_ons')

        self.wait_code(Stimulus_length)

        # if stim_nr == 1 or stim_nr == 3:
        self.permanent_display()
        # else:
        #     self.screen.fill(Screen_Col)
        # pygame.display.flip()
        if stim_nr == 1:
            force_acquisition.trigg_collection('stim1_offs')
        elif stim_nr == 2:
            force_acquisition.trigg_collection('stim2_offs')
        else:
            force_acquisition.trigg_collection('stim3_offs')

    def force_calibration(self, force_lvl, zone, color=stim_color, col_cal_start=LIGHT_LIGHT_GREY, indicator=True,
                          pr=False, foreperiod=0):
        '''
        Shows a force calibration bar.
        Recieves data from the NI_data_collection proccess.

        Runs on a continuos loop. Everytime the loop runs and the force is in the green area,
        adds 1 to a list. If the force is outside the greeen area - clears list.
        After a set ammout of repetitions (defined in time_delay) in which the force is in the green,
        continiues automatically to next line of code.
        :param color_in_range:
        :param color_out_range:
        :param time_delay: int, number of repetitions within green area. acts as a time delay.
    :return:
        '''
        self.permanent_display()
        calibration = True
        if force_lvl == self.force_level[0]:
            while calibration:
                if zone == 1:
                    self.Does_he_want_out()
                    self.wait_code(0.4)
                    pygame.draw.circle(self.screen, col_cal_start,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       fixation_size)
                    pygame.display.flip()
                    force_acquisition.trigg_collection('stim_cal_start_ons')
                    self.wait_code(Stimulus_length)
                    self.permanent_display()
                    pygame.display.flip()
                    force_acquisition.trigg_collection('stim_cal_start_offs')
                    break
                else:
                    self.Does_he_want_out()
                    force = between_process_force_list[-1]
                    if force > self.force_margin_nf[pr]:
                        pygame.draw.circle(self.screen, col_cal_start,
                                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                           stim_circle_size)
                        pygame.display.flip()
                        force_acquisition.trigg_collection('stim_cal_end_ons')
                        self.wait_code(Stimulus_length)
                        self.screen.fill(Screen_Col)
                        pygame.display.flip()
                        force_acquisition.trigg_collection('stim_cal_end_offs')
                        # response window
                        self.wait_code(after_response_time, indicator=True, force_condition=force_lvl, pr=pr,
                                       foreperiod=foreperiod)
                        break
        else:
            while calibration:
                if zone == 1:
                    self.Does_he_want_out()
                    # force recording
                    force = between_process_force_list[-1]
                    force_reference_color = 170
                    force_gradient_color = round(
                        Screen_Col[0] - force * ((force_reference_color - Screen_Col[0]) / force_lvl))
                    if force_gradient_color > force_reference_color:
                        force_gradient_color = force_reference_color
                    pygame.draw.circle(self.screen, color,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    if force_gradient_color > 255:
                        force_gradient_color = 255
                    elif force_gradient_color < 0:
                        force_gradient_color = 0
                    pygame.draw.circle(self.screen, [force_gradient_color, force_gradient_color, force_gradient_color],
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size - 1)
                    pygame.display.flip()
                    self.Does_he_want_out()
                    if force > force_lvl:  # + force_range[0]
                        # self.wait_code(0.2)
                        pygame.draw.circle(self.screen, col_cal_start,
                                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                           fixation_size)
                        pygame.display.flip()
                        force_acquisition.trigg_collection('stim_cal_start_ons')
                        self.wait_code(Stimulus_length)
                        self.permanent_display()
                        pygame.display.flip()
                        force_acquisition.trigg_collection('stim_cal_start_offs')
                        break
                else:
                    self.Does_he_want_out()
                    force = between_process_force_list[-1]
                    if force <= self.force_level[1] - self.force_margin_f[pr]:  # and FeedB == 1
                        pygame.draw.circle(self.screen, col_cal_start,
                                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                           stim_circle_size)
                        pygame.display.flip()
                        force_acquisition.trigg_collection('stim_cal_end_ons')
                        self.screen.fill(Screen_Col)
                        pygame.display.flip()
                        self.wait_code(Stimulus_length)
                        force_acquisition.trigg_collection('stim_cal_end_offs')
                        # response window
                        self.wait_code(after_response_time, indicator=True, force_condition=force_lvl, pr=pr,
                                       foreperiod=foreperiod)
                        break

    def wait_code(self, wait_period, indicator=False, force_condition=0, pr=1, foreperiod=False):
        response_flag = False
        timeout_end = pylsl.local_clock() + wait_period
        while pylsl.local_clock() < timeout_end:
            if pylsl.local_clock() > timeout_end:
                break

            # # in case it is the response of the participant, we don't want to give him a notice that the force was
            # too low and make him redo the trial. # the response_flag ensures that if a drop comes after 0.5 time of
            # the foreperiod time then it is a valid response, # and eliminates the warning and redoing of the trial.
            # The response_flag is False by default. only when it is the response window, which means there is a
            # value in the foreperiod # (foreperiod != False) this will happen.
            if foreperiod is not False and abs(pylsl.local_clock() - timeout_end) >= foreperiod * 0.10:
                response_flag = True

            if indicator is True and force_condition > 0 and response_flag is False:
                force = between_process_force_list[-1]
                if force >= self.force_level[1] + self.force_margin_f[pr]:
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    clip = pygame.Rect((0, 0, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                    pygame.time.delay(200)
                    self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

                elif force <= self.force_level[1] - self.force_margin_f[pr]:
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    clip = pygame.Rect((0, self.screen_centery, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                    pygame.time.delay(200)
                    self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

            if indicator == True and force_condition == 0 and response_flag == False:
                force = between_process_force_list[-1]
                if force >= self.force_level[0] + self.force_margin_nf[pr]:
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    clip = pygame.Rect((0, 0, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                    pygame.time.delay(200)
                    self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

                elif force <= self.force_level[0] - self.force_margin_nf[pr]:
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    clip = pygame.Rect((0, self.screen_centery, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                    pygame.time.delay(200)
                    self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

    def run_trial(self, Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr):

        #  Main function collecting all the other functions useful for a trial
        self.Does_he_want_out()  # checks if ESCAPE was pressed
        self.total_trial_num = self.total_trial_num + 1
        self.CSV_df_local.loc[self.total_trial_num, 'Trial'] = self.total_trial_num

        if Pr == 0:
            self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(0)
        else:
            self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(1)

        self.CSV_df_local.loc[self.total_trial_num, 'Foreperiod'] = str(Foreperiod)
        self.CSV_df_local.loc[self.total_trial_num, 'force_lvl'] = str(force_lvl)
        self.CSV_df_local.loc[self.total_trial_num, 'Feedback'] = str(Feed_back)

        # which level of force to use
        if Trial_nr == 0:
            if force_lvl == self.force_level[0]:
                self.display_text_on_screen(text_str='NO FORCE')
            else:
                self.display_text_on_screen(text_str='FORCE')

        self.wait_code(0.8)
        if force_lvl == self.force_level[1]:
            self.display_text_on_screen(text_str='PRESS')
            self.wait_code(0.6)
        # permanent display
        self.permanent_display()
        self.CSV_df_local.loc[self.total_trial_num, 'Trial_start'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['trial_start'])
        if not Only_visual:
            # Force calibration start
            self.force_calibration(force_lvl, 1, indicator=True, pr=Pr, foreperiod=Foreperiod)
        # first jitter
        self.wait_code(PreStim, indicator=True, force_condition=force_lvl, pr=Pr)
        if not self.redo_trial:
            self.stimuli_display(1)
            self.wait_code(trial_SOA, indicator=True, force_condition=force_lvl, pr=Pr)
            if not self.redo_trial:
                self.stimuli_display(2)
                # second jitter
                self.wait_code(PreStim, indicator=True, force_condition=force_lvl, pr=Pr)
                if not self.redo_trial:
                    self.stimuli_display(3)
                    if not Only_visual:
                        # Force calibration end
                        self.force_calibration(force_lvl, 2, indicator=True, pr=Pr, foreperiod=Foreperiod)
        if self.redo_trial:
            self.redo_trial = False
            self.trigg_outlet.push_sample(['trial_end'])
            self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
            self.CSV_df_local.loc[self.total_trial_num, 'bad_trial'] = 1
            self.run_trial(Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr)

        else:
            self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['trial_end'])
            self.CSV_df_local.loc[self.total_trial_num, 'bad_trial'] = 0

    ######## mvc ##########


class mvc_task():

    def MVC_collect(self):
        '''
        '''
        MVC_press = []
        t_end = pylsl.local_clock() + MVC_window
        while pylsl.local_clock() < t_end:
            self.Does_he_want_out()
            force = between_process_force_list[-1]
            MVC_press.append(force)
        [x for x in MVC_press if x > MVC_threshold]
        self.subj_MVC.append(np.mean(MVC_press))
        print(self.subj_MVC)

    def MVC_trial(self, MVC_trial_num):
        self.Does_he_want_out()  # checks if ESCAPE was pressed
        self.MVC_CSV.loc[MVC_trial_num, 'Trial'] = MVC_trial_num
        self.display_text_on_screen(text_str='Ready?')
        self.wait_code(1.5)
        self.display_text_on_screen(text_str='3')
        self.wait_code(1)
        self.display_text_on_screen(text_str='2')
        self.wait_code(1)
        self.display_text_on_screen(text_str='1')
        self.wait_code(1)
        self.display_text_on_screen(text_str='PRESS!')
        self.trigg_outlet.push_sample(['MVC_press_start'])
        self.MVC_CSV.loc[MVC_trial_num, 'MVC_press_start'] = pylsl.local_clock()
        if not Only_visual:
            self.MVC_collect()
        # markers_collection('Press_end')
        self.trigg_outlet.push_sample(['MVC_press_end'])
        # Relax period
        self.MVC_CSV.loc[MVC_trial_num, 'MVC_press_end'] = pylsl.local_clock()
        self.display_text_on_screen(text_str='RELAX!',
                                    text_str_5='Press space')
        self.wait_for_press()
