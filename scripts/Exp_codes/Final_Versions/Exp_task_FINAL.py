import pygame
import pylsl
import pandas as pd
import numpy as np
import os
import socket as s
from force_acquisition import trigg_collection as tr_coll
from force_acquisition import ni_data_collection as force_data
import Parameters_FINAL as Par

LabRecorder_path = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\scripts\Exp_codes\LabRec" \
                   r"\LabRecorder_Tests.lnk "
csv_output_local = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\data\Local\HBFS\CSV\\"

Full_screen = False
size = 1400, 700
Screen_Col = Par.LIGHT_GREY
text_color = Par.WHITE


class ExperimentTask:
    def __init__(self):
        pygame.init()
        self.CSV_main_exp = ''
        self.font = pygame.font.SysFont("Arial", 30)
        self.text_color = text_color
        self.size = size
        self.Full_screen = Full_screen
        if Full_screen is False:
            self.screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.screen = pygame.display.set_mode(size, pygame.FULLSCREEN)
        self.screen_cnty = self.screen.get_rect().centery
        self.screen_cntx = self.screen.get_rect().centerx
        self.total_trial_num = 0
        self.CSV_main_exp = pd.DataFrame()
        self.CSV_MVC = pd.DataFrame()
        self.redo_trial = False

    def display_text_on_screen(self, text_str='', text_str_2='', text_str_3='', text_str_4='', text_str_5=''):
        self.screen.fill(Screen_Col)
        pygame.display.flip()

        text = self.font.render(text_str, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen_cntx
        textrect.centery = self.screen_cnty - 50
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_2, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen_cntx
        textrect.centery = self.screen_cnty
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_3, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen_cntx
        textrect.centery = self.screen_cnty + 50
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_4, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen_cntx
        textrect.centery = self.screen_cnty + 100
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_5, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen_cntx
        textrect.centery = self.screen_cnty + 150
        self.screen.blit(text, textrect)

        pygame.display.flip()

    def exp1_intro(self):
        self.display_text_on_screen(text_str='Hello and welcome to our experiment!!!',
                      text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='To complete the experiment you will have to use different force levels.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='We will start with a small practice.',
            text_str_2='This will help you to understand how to use the force correctly throughout the experiment.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def force_instruction_practice(self):
        self.display_text_on_screen(
            text_str='In this part, before the start of each trial you will see a screen with the word FORCE.',
            text_str_2='This screen will be followed by another screen with the word PRESS.',
            text_str_3='After these screens, a static black empty circle will appear in the center of the screen.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='At this point you will must start to press the force transducer with you index finger.',
            text_str_2='Press gradually the sensor (do not put an exaggerated amount of force).',
            text_str_3='While you are pressing, you will see a colour gradient inside the empty circle changing '
                       'accordingly.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='At a certain moment you will see a small red dot appearing inside the empty circle.',
            text_str_2='This means that you have reached the RIGHT AMOUNT OF FORCE.',
            text_str_3='IMPORTANT: from this moment, what you have to do is to MAINTAIN THE FORCE AS STABLE AS '
                       'POSSIBLE.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='While maintaining the force, you will see two black dots appearing in sequence inside the empty circle.',
            text_str_2='these two black dots are separated by a specific interval of time.',
            text_str_3='IMPORTANT: This is the interval of time that you have to memorize.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='After the second black dot has disappeared, a third dot of a different colour (a light grey), will appear.',
            text_str_2='At this point what you have to do is to REPRODUCE THE PREVIOUS INTERVAL (between the black dots).',
            text_str_3='HOW TO DO THAT: when you think that the same amount of time is passed, release the finger from the sensor.',
            text_str_4='The removal of the finger will be indicated by the appearance of a black dot.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='IMPORTANT: the maintenance of a constant force is required!!!',
            text_str_2='Big variations in force before the right time of response (at the end of reproduction period) will determine a wrong trial.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='In case your force will be too high, you will see the half-superior part of the circle become red.',
            text_str_2='In case your force will be too low, you will see the half-inferior part of the circle become red.',
            text_str_3='In both the cases, the trial will be wrong and you will have to repeat it.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='If the instruction are clear, you can start with the first part of the practice.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def no_force_instruction_practice(self):
        self.display_text_on_screen(
            text_str='AMAZING!',
            text_str_2='Now we will pass to the second part of the practice.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='In this case you will see a screen with the word no force "NO FORCE".',
            text_str_2='Conversely from the first part, in this case you must not press the sensor from the start of the trial (rest your finger).',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='The trials will be the same of the ones you met in the previous part.',
            text_str_2='There will be the same two 2 black dots separated by an amount of time that you have to memorize.',
            text_str_3='After these, a gap time and the light grey dots (that tells you the start of the reproduction period) will appear.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='WHAT IS DIFFERENT?',
            text_str_2='in this case, when you think that the reproduction period is finished, you will have to press the the force transducer.',
            text_str_3='IMPORTANT: the force transducer is sensible enough, you do not need a big pressure!',
            text_str_4='Press it like you would press a key in the keyboard.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='As before, your response (end of the reproduction) will be marked by a black dot.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='If the instruction are clear, you can start with the second part of the practice.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def real_exp_instructions(self):
        self.display_text_on_screen(
            text_str='WONDERFUL!',
            text_str_2='Now you are ready for the real experiment!',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='In the real experiment you will play with both the force conditions',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='throughout the experiment you will have breaks after a certain amount of trials',
            text_str_2='During this period you can relax a bit',
            text_str_3='You can restart automatically a new trial pressing SPACE',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.display_text_on_screen(
            text_str='You can call the experimenter in every moment during the experiment',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def ready_screen(self):
        self.display_text_on_screen(text_str='Ready?',
                      text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def question_screen(self):
        self.display_text_on_screen(text_str='Was the second interval longer or shorter?',
                      text_str_2='A = shorter                D = longer',
                      text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def pract_end(self):
        self.display_text_on_screen(text_str='Good! You finished the practice',
                      text_str_2='to continue, Press SPACE key')
        self.wait_for_press()

    def exp_end(self):
        self.display_text_on_screen(text_str='Good! You finished the experiment',
                      text_str_5='to continue, Press SPACE key')
        self.wait_for_press()

    def thanks(self):
        self.display_text_on_screen(text_str='Thanks for the participation',
                      text_str_2='To finish, Press SPACE key')
        self.wait_for_press()

    def end_block(self, Nr_curr_block, nr_blocks):
        self.display_text_on_screen(text_str='Good! Take a break',
                                    text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                    text_str_5='to continue, Press SPACE key')
        self.wait_for_press()

    def mvc_instructions(self):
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

    def wait_for_press(self):
        """
        Wait until a key is pressed
        """
        pygame.event.clear()
        continue_flag = True
        while continue_flag:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        # self.cur_key = "SPACE"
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
                        self.does_he_want_out()

    def does_he_want_out(self):
        """
        Checks last pygame events to see if ESCAPE button was presses.
        if so, moves to the exit screen.
        """
        pygame.event.clear()
        for event in pygame.event.get():
            if event.key == pygame.K_ESCAPE:
                self.Save_csv()
                self.quit_exp()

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
                force = force_data.between_process_force_list[-1]
                # force = between_process_force_list[-1]
                if force >= self.force_level[1] + self.force_margin_f[pr]:
                    pygame.draw.circle(self.screen, Par.BLACK, (self.screen_cntx, self.screen_cnty),
                                       Par.stim_circle_size, width=1)
                    clip = pygame.Rect((0, 0, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, Par.RED, (self.screen_cntx, self.screen_cnty), Par.stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    tr_coll('stim_cal_end_ons')
                    pygame.time.delay(200)
                    tr_coll('stim_cal_end_offs')
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

                elif force <= self.force_level[1] - self.force_margin_f[pr]:
                    pygame.draw.circle(self.screen, Par.BLACK, (self.screen_cntx, self.screen_cnty),
                                       Par.stim_circle_size, width=1)
                    clip = pygame.Rect((0, self.screen_cnty, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, Par.RED, (self.screen_cntx, self.screen_cnty), Par.stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    tr_coll('stim_cal_end_ons')
                    pygame.time.delay(200)
                    tr_coll('stim_cal_end_offs')
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

            if indicator == True and force_condition == 0 and response_flag == False:
                force = force_data.between_process_force_list[-1]
                # force = between_process_force_list[-1]
                if force >= self.force_level[0] + self.force_margin_nf[pr]:
                    pygame.draw.circle(self.screen, Par.BLACK, (self.screen_cntx, self.screen_cnty),
                                       Par.stim_circle_size, width=1)
                    clip = pygame.Rect((0, 0, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, Par.RED, (self.screen_cntx, self.screen_cnty), Par.stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    tr_coll('stim_cal_end_ons')
                    pygame.time.delay(200)
                    tr_coll('stim_cal_end_offs')
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

                elif force <= self.force_level[0] - self.force_margin_nf[pr]:
                    pygame.draw.circle(self.screen, Par.BLACK, (self.screen_cntx, self.screen_cnty),
                                       Par.stim_circle_size, width=1)
                    clip = pygame.Rect((0, self.screen_cnty, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, Par.RED, (self.screen_cntx, self.screen_cnty), Par.stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    tr_coll('stim_cal_end_ons')
                    pygame.time.delay(200)
                    tr_coll('stim_cal_end_offs')
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    pygame.time.delay(1000)
                    break

    def Save_csv(self, csv_path):
        self.CSV_main_exp.to_csv(csv_path + 'Prova.csv', index=False)

    def quit_exp(self):
        # End of the experiment
        pygame.display.quit()
        pygame.quit()
        # close the process
        # Ni_collect_process.terminate()
        # if app.LabRecorder_var != 0:
        #     s.sendall(b"stop\n")
        #     os.system("taskkill /f /im LabRecorder.exe")
        # if app.Keyboard_var != 0:
        # os.system("taskkill /f /im Keyboard.exe")
        exit()
        quit()

    def force_calibration(self, force_lvl, zone, color=Par.stim_color, col_cal_start=Par.LIGHT_LIGHT_GREY,
                          indicator=True, pr=False, foreperiod=0):
        """
        Shows a force calibration bar.
        Recieves data from the NI_data_collection process.

        Runs on a continuos loop. Everytime the loop runs and the force is in the green area,
        adds 1 to a list. If the force is outside the green area - clears list.
        After a set ammout of repetitions (defined in time_delay) in which the force is in the green,
        continiues automatically to next line of code.
        :param foreperiod:
        :param pr:
        :param zone:
        :param indicator:
        :param col_cal_start:
        :param color:
        :param force_lvl:
        :param color_in_range:
        :param color_out_range:
        :param time_delay: int, number of repetitions within green area. acts as a time delay.
    :return:
        """
        self.permanent_display()
        calibration = True
        if force_lvl == self.force_level[0]:
            while calibration:
                if zone == 1:
                    self.does_he_want_out()
                    self.wait_code(0.4)
                    # self.stim_creation()
                    pygame.draw.circle(self.screen, col_cal_start, (self.screen_cntx, self.screen_cnty),
                                       Par.fixation_size)
                    pygame.display.flip()
                    tr_coll('stim_cal_start_ons')
                    self.wait_code(Par.Stimulus_length)
                    self.permanent_display()
                    pygame.display.flip()
                    tr_coll('stim_cal_start_offs')
                    break
                else:
                    self.does_he_want_out()
                    force = force_data.between_process_force_list[-1]
                    # force = between_process_force_list[-1]
                    if force > self.force_margin_nf[pr]:
                        pygame.draw.circle(self.screen, col_cal_start, (self.screen_cntx, self.screen_cnty),
                                           Par.stim_circle_size)
                        pygame.display.flip()
                        tr_coll('stim_cal_end_ons')
                        self.wait_code(Par.Stimulus_length)
                        self.screen.fill(Screen_Col)
                        pygame.display.flip()
                        tr_coll('stim_cal_end_offs')
                        # response window
                        self.wait_code(Par.after_response_time, indicator=True, force_condition=force_lvl, pr=pr,
                                       foreperiod=foreperiod)
                        break
        else:
            while calibration:
                if zone == 1:
                    self.does_he_want_out()
                    # force recording
                    force = force_data.between_process_force_list[-1]
                    # force = between_process_force_list[-1]
                    force_reference_color = Par.grad_colour1
                    force_gradient_color = round(
                        Screen_Col[0] - force * ((force_reference_color - Screen_Col[0]) / force_lvl))
                    if force_gradient_color > force_reference_color:
                        force_gradient_color = force_reference_color
                    pygame.draw.circle(self.screen, color, (self.screen_cntx, self.screen_cnty),
                                       Par.stim_circle_size, width=1)
                    if force_gradient_color > Par.grad_colour2:
                        force_gradient_color = Par.grad_colour2
                    elif force_gradient_color < 0:
                        force_gradient_color = 0
                    pygame.draw.circle(self.screen, [force_gradient_color, force_gradient_color, force_gradient_color],
                                       (self.screen_cnty, self.screen_cnty),
                                       Par.stim_circle_size - 1)
                    pygame.display.flip()
                    self.does_he_want_out()
                    if force > force_lvl:  # + force_range[0]
                        pygame.draw.circle(self.screen, col_cal_start, (self.screen_cnty, self.screen_cnty),
                                           Par.fixation_size)
                        pygame.display.flip()
                        tr_coll('stim_cal_start_ons')
                        self.wait_code(Par.Stimulus_length)
                        self.permanent_display()
                        pygame.display.flip()
                        tr_coll('stim_cal_start_offs')
                        break
                else:
                    self.does_he_want_out()
                    force = force_data.between_process_force_list[-1]
                    # force = between_process_force_list[-1]
                    if force <= self.force_level[1] - self.force_margin_f[pr]:  # and FeedB == 1
                        pygame.draw.circle(self.screen, col_cal_start, (self.screen_cntx, self.screen_cnty),
                                           Par.stim_circle_size)
                        pygame.display.flip()
                        tr_coll('stim_cal_end_ons')
                        self.screen.fill(Screen_Col)
                        pygame.display.flip()
                        self.wait_code(Par.Stimulus_length)
                        tr_coll('stim_cal_end_offs')
                        # response window
                        self.wait_code(Par.after_response_time, indicator=True, force_condition=force_lvl, pr=pr,
                                       foreperiod=foreperiod)
                        break

    def MVC_collect(self, MVC_window, MVC_threshold, subj_MVC):
        """
        Collect the force force for the maximum voluntary contraction
        """
        MVC_press = []
        t_end = pylsl.local_clock() + MVC_window
        while pylsl.local_clock() < t_end:
            pygame.event.clear()
            self.does_he_want_out()
            force = force_data.between_process_force_list[-1]
            # force = between_process_force_list[-1]
            MVC_press.append(force)
        [x for x in MVC_press if x > MVC_threshold]
        self.subj_MVC.append(np.mean(MVC_press))
        print(self.subj_MVC)

    def permanent_display(self, color=Par.Permanent_color, size=Par.Permanent_size):
        """
        Displays a fixation dot.
        :param color: tuple, color (default defined in the beginning of the code)
        :param size: int, size (default defined in the beginning of the code)
        :param time: int, time of display (default defined in the beginning of the code).
        :return:
        """

        pygame.event.clear()
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        pygame.draw.circle(self.screen, color, (self.screen_cntx, self.screen_cnty), size,
                           width=1)
        pygame.display.flip()

    def stimuli_display(self, stim_nr):
        """
        Displays the stimuli on screen.
        :param stim_nr:
        :param color: tuple, color of stimuli
        :return:
        """
        # Display the stimuli for period of time
        pygame.event.clear()
        self.permanent_display()
        # show the stimulus
        if stim_nr == 1 or stim_nr == 2:
            pygame.draw.circle(self.screen, Par.BLACK, (self.screen_cntx, self.screen_cnty), Par.stim_circle_size)
        else:
            pygame.draw.circle(self.screen, Par.LIGHT_LIGHT_GREY, (self.screen_cntx, self.screen_cntx),
                               Par.stim_circle_size)
        pygame.display.flip()
        if stim_nr == 1:
            tr_coll('stim1_ons')
        elif stim_nr == 2:
            tr_coll('stim2_ons')
        else:
            tr_coll('stim3_ons')
        self.wait_code(Par.Stimulus_length)
        self.permanent_display()
        if stim_nr == 1:
            tr_coll('stim1_offs')
        elif stim_nr == 2:
            tr_coll('stim2_offs')
        else:
            tr_coll('stim3_offs')

    # =============
    # -- Run trials
    # ===============

    def run_trial_OnlyStimuli(self, Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr):
        """
        Displays a fixation dot.
        :param color: tuple, color (default defined in the beginning of the code)
        :param size: int, size (default defined in the beginning of the code)
        :param time: int, time of display (default defined in the beginning of the code).
        :return:
        """
        #  Main function collecting all the other functions useful for a trial
        # out()  # checks if ESCAPE was pressed
        self.total_trial_num = self.total_trial_num + 1
        self.CSV_main_exp.loc[self.total_trial_num, 'Trial'] = self.total_trial_num

        if Pr == 0:
            self.CSV_main_exp.loc[self.total_trial_num, 'Practice'] = str(0)
        else:
            self.CSV_main_exp.loc[self.total_trial_num, 'Practice'] = str(1)

        self.CSV_main_exp.loc[self.total_trial_num, 'Foreperiod'] = str(Foreperiod)
        self.CSV_main_exp.loc[self.total_trial_num, 'force_lvl'] = str(force_lvl)
        self.CSV_main_exp.loc[self.total_trial_num, 'Feedback'] = str(Feed_back)

        self.wait_code(0.8)
        # permanent display
        self.permanent_display()
        tr_coll('trial_start')
        self.wait_code(PreStim)
        self.stimuli_display(1)
        self.wait_code(Foreperiod)
        self.stimuli_display(2)
        self.wait_code(PreStim)
        self.stimuli_display(3)
        # save csv file (maybe not)
        self.Save_csv(csv_output_local)

    def run_trial_MVC(self, MVC_trial_num):
        """
        Displays a fixation dot.
        :param color: tuple, color (default defined in the beginning of the code)
        :param size: int, size (default defined in the beginning of the code)
        :param time: int, time of display (default defined in the beginning of the code).
        :return:
        """
        self.does_he_want_out()  # checks if ESCAPE was pressed
        self.CSV_MVC.loc[MVC_trial_num, 'Trial'] = MVC_trial_num
        self.display_text_on_screen(text_str='Ready?')
        self.wait_code(1.5)
        self.display_text_on_screen(text_str='3')
        self.wait_code(1)
        self.display_text_on_screen(text_str='2')
        self.wait_code(1)
        self.display_text_on_screen(text_str='1')
        self.wait_code(1)
        self.display_text_on_screen(text_str='PRESS!')
        tr_coll(['MVC_press_start'])
        self.MVC_collect()
        tr_coll(['MVC_press_end'])
        # Relax period
        self.CSV_MVC.loc[MVC_trial_num, 'MVC_press_end'] = pylsl.local_clock()
        self.display_text_on_screen(text_str='RELAX!',
                                    text_str_5='Press space')
        self.wait_code(1)
        # save csv file
        self.Save_csv(csv_output_local)

    def run_trial_HBFS(self, Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr):
        """
        Displays a fixation dot.
        :param color: tuple, color (default defined in the beginning of the code)
        :param size: int, size (default defined in the beginning of the code)
        :param time: int, time of display (default defined in the beginning of the code).
        :return:
        """

        #  Main function collecting all the other functions useful for a trial
        # checks if ESCAPE was pressed
        self.total_trial_num = self.total_trial_num + 1
        self.CSV_main_exp.loc[self.total_trial_num, 'Trial'] = self.total_trial_num

        if Pr == 0:
            self.CSV_main_exp.loc[self.total_trial_num, 'Practice'] = str(0)
        else:
            self.CSV_main_exp.loc[self.total_trial_num, 'Practice'] = str(1)

        self.CSV_main_exp.loc[self.total_trial_num, 'Foreperiod'] = str(Foreperiod)
        self.CSV_main_exp.loc[self.total_trial_num, 'force_lvl'] = str(force_lvl)
        self.CSV_main_exp.loc[self.total_trial_num, 'Feedback'] = str(Feed_back)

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
        tr_coll('trial_start')
        # Force calibration start
        self.force_calibration(force_lvl, 1, indicator=True, pr=Pr, foreperiod=Foreperiod)
        # first jitter
        self.wait_code(PreStim, indicator=True, force_condition=force_lvl, pr=Pr)
        if not self.redo_trial:
            self.stimuli_display(1)
            self.wait_code(Foreperiod, indicator=True, force_condition=force_lvl, pr=Pr)
            if not self.redo_trial:
                self.stimuli_display(2)
                # second jitter
                self.wait_code(PreStim, indicator=True, force_condition=force_lvl, pr=Pr)
                if not self.redo_trial:
                    self.stimuli_display(3)
                    # Force calibration end
                    self.force_calibration(force_lvl, 2, indicator=True, pr=Pr, foreperiod=Foreperiod)
        if self.redo_trial:
            self.redo_trial = False
            tr_coll('trial_end')
            self.CSV_main_exp.loc[self.total_trial_num, 'bad_trial'] = 1
            self.run_trial(Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr)

        else:
            tr_coll('trial_end')
            self.CSV_main_exp.loc[self.total_trial_num, 'bad_trial'] = 0
        # save csv file
        self.Save_csv(csv_output_local)