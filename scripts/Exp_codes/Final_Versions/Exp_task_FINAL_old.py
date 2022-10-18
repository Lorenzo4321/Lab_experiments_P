import pygame
import pylsl
import pandas as pd
from force_acquisition import trigg_collection as tr_coll
from force_acquisition import ni_data_collection as force_data
import Parameters_FINAL as Par

# Paths programs needed
# if Display2_pc is True:
#     LabRecorder_path = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\scripts\Exp_codes" \
#                        r"\LabRec\LabRecorder_Disp2_HBFS.lnk "
#     Keyboard_path = r"c:\Users\owner\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
#     csv_output_local = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2" \
#                        r"\HBFS\CSV\\ "
# else:
#     LabRecorder_path = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\scripts\Exp_codes\LabRec" \
#                        r"\LabRecorder_Tests.lnk "
csv_output_local = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\data\Local\HBFS\CSV\\"

Full_screen = False
size = 1400, 700
Screen_Col = Par.LIGHT_GREY
text_color = Par.WHITE


class MotorReproductionTask:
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

    def force_calibration(self, force_lvl, zone, color=Par.stim_color, col_cal_start=Par.LIGHT_LIGHT_GREY,
                          indicator=True,
                          pr=False, foreperiod=0):
        """
        Shows a force calibration bar.
        Recieves data from the NI_data_collection process.

        Runs on a continuos loop. Everytime the loop runs and the force is in the green area,
        adds 1 to a list. If the force is outside the green area - clears list.
        After a set ammout of repetitions (defined in time_delay) in which the force is in the green,
        continiues automatically to next line of code.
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
                    out()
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
                    out()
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
                    out()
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
                    out()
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
                    out()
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
                    disp_txt('Redo trial')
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
                    disp_txt('Redo trial')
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
                    disp_txt('Redo trial')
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
                    disp_txt('Redo trial')
                    pygame.time.delay(1000)
                    break

    def run_trial(self, Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr):

        #  Main function collecting all the other functions useful for a trial
        out()  # checks if ESCAPE was pressed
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
                disp_txt(text_str='NO FORCE')
            else:
                disp_txt(text_str='FORCE')

        self.wait_code(0.8)
        if force_lvl == self.force_level[1]:
            disp_txt(text_str='PRESS')
            self.wait_code(0.6)
        # permanent display
        self.permanent_display()
        tr_coll('trial_start')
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
            tr_coll('trial_end')
            self.CSV_main_exp.loc[self.total_trial_num, 'bad_trial'] = 1
            self.run_trial(Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr)

        else:
            tr_coll('trial_end')
            self.CSV_main_exp.loc[self.total_trial_num, 'bad_trial'] = 0


class MVC_task():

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


class OnlyStimuli:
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

    def MVC_collect(self, MVC_window, MVC_threshold):
        """
        Collect the force force for the maximum voluntary contraction
        """
        MVC_press = []
        t_end = pylsl.local_clock() + MVC_window
        while pylsl.local_clock() < t_end:
            pygame.event.clear()
            out()
            force = force_data.between_process_force_list[-1]
            # force = between_process_force_list[-1]
            MVC_press.append(force)
        [x for x in MVC_press if x > MVC_threshold]
        self.subj_MVC.append(np.mean(MVC_press))
        print(self.subj_MVC)

    def run_trial_MVC(self, MVC_trial_num):
        out()  # checks if ESCAPE was pressed
        self.MVC_CSV.loc[MVC_trial_num, 'Trial'] = MVC_trial_num
        disp_txt(text_str='Ready?')
        self.wait_code(1.5)
        disp_txt(text_str='3')
        self.wait_code(1)
        disp_txt(text_str='2')
        self.wait_code(1)
        disp_txt(text_str='1')
        self.wait_code(1)
        disp_txt(text_str='PRESS!')
        tr_coll(['MVC_press_start'])
        if not Only_visual:
            self.MVC_collect()
        tr_coll(['MVC_press_end'])
        # Relax period
        self.CSV_MVC.loc[MVC_trial_num, 'MVC_press_end'] = pylsl.local_clock()
        disp_txt(text_str='RELAX!',
                 text_str_5='Press space')
        wait_p()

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

    def wait_code(self, wait_period, indicator=False, force_condition=0, pr=1, foreperiod=False):
        response_flag = False
        timeout_end = pylsl.local_clock() + wait_period
        while pylsl.local_clock() < timeout_end:
            if pylsl.local_clock() > timeout_end:
                break

    def create_csv(self, csv_path):
        self.CSV_main_exp.to_csv(csv_path + 'Prova.csv', index=False)

    def run_trial(self, Foreperiod, PreStim, force_lvl, Feed_back, Trial_nr, Pr):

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
        self.create_csv(csv_output_local)
