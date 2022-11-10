
def wait_code(self, wait_period, indicator=False, force_condition=0, pr=1, foreperiod=False):
    response_flag = False
    timeout_end = pylsl.local_clock() + wait_period
    while pylsl.local_clock() < timeout_end:
        if pylsl.local_clock() > timeout_end:
            break
        '''
        in case it is the response of the participant, we don't want to give him a notice that the force was too low 
        and make him redo the trial.
        the response_flag ensures that if a drop comes after 0.5 time of the foreperiod time then it is a valid 
        response,
        and eliminates the warning and redoing of the trial.
        The response_flag is False by default. only when it is the response window, which means there is a value in 
        the foreperiod
        (foreperiod != False) this will happen.
        '''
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
                self.wait_code(0.2)
                self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                self.redo_trial = True
                self.display_text_on_screen('Redo trial')
                self.wait_code(1)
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
                self.wait_code(0.2)
                self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                self.redo_trial = True
                self.display_text_on_screen('Redo trial')
                self.wait_code(1)
                break

        if indicator is True and force_condition == 0 and response_flag is False:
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
                self.wait_code(0.2)
                self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                self.redo_trial = True
                self.display_text_on_screen('Redo trial')
                self.wait_code(1)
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
                self.wait_code(0.2)
                self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                self.redo_trial = True
                self.display_text_on_screen('Redo trial')
                self.wait_code(1)
                break

        if foreperiod is not False and abs(pylsl.local_clock() - timeout_end) >= foreperiod * 0.10:
            response_flag = True

            force = between_process_force_list[-1]
            # Force trials
            if force >= self.force_level[1] + self.force_margin_f[pr]:
                pygame.draw.circle(self.screen, BLACK,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   stim_circle_size, width=1)
                clip = pygame.Rect((0, 0, self.screen.get_width(), self.screen.get_height() // 2))
                self.screen.set_clip(clip)
                pygame.draw.circle(self.screen, RED,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   stim_circle_size)
            elif force <= self.force_level[1] - self.force_margin_f[pr]:
                pygame.draw.circle(self.screen, BLACK,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   stim_circle_size, width=1)
                clip = pygame.Rect((0, self.screen_centery, self.screen.get_width(), self.screen.get_height() // 2))
                self.screen.set_clip(clip)
                pygame.draw.circle(self.screen, RED,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   stim_circle_size)
            # No force trials
            elif force >= self.force_level[0] + self.force_margin_nf[pr]:
                pygame.draw.circle(self.screen, BLACK,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   stim_circle_size, width=1)
                clip = pygame.Rect((0, 0, self.screen.get_width(), self.screen.get_height() // 2))
                self.screen.set_clip(clip)
                pygame.draw.circle(self.screen, RED,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   stim_circle_size)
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
            self.wait_code(0.2)
            self.trigg_outlet.push_sample(['stim_cal_end_offs'])
            self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
            self.redo_trial = True
            self.display_text_on_screen('Redo trial')
            self.wait_code(1)
            break















self.permanent_display()
calibration = True
if force_lvl == self.force_level[0]:  # NO FORCE
    while calibration:
        if zone == 1:
            self.Does_he_want_out()
            self.wait_code(0.4)
            pygame.draw.circle(self.screen, col_cal_start,
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               fixation_size)
            pygame.display.flip()
            self.trigg_outlet.push_sample(['stim_cal_start_ons'])
            self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_ons'] = pylsl.local_clock()
            self.wait_code(Stimulus_length)
            self.permanent_display()
            pygame.display.flip()
            self.trigg_outlet.push_sample(['stim_cal_start_offs'])
            self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_offs'] = pylsl.local_clock()
            break
        else:
            self.Does_he_want_out()
            force = between_process_force_list[-1]
            if force > self.force_margin_nf[pr]:
                pygame.draw.circle(self.screen, col_cal_end,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   stim_circle_size)
                pygame.display.flip()
                self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                self.wait_code(Stimulus_length)
                self.screen.fill(Screen_Col)
                pygame.display.flip()
                self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                # response window
                self.wait_code(after_response_time, indicator=True, force_condition=force_lvl, pr=pr,
                               foreperiod=foreperiod)
                break
else:
    while calibration:
        if zone == 1:
            self.Does_he_want_out()
            force = between_process_force_list[-1]
            force_reference_color = Ref_grad_col
            force_gradient_color = round(
                Screen_Col[0] - force * ((force_reference_color - Screen_Col[0]) / force_lvl))
            if force_gradient_color > force_reference_color:
                force_gradient_color = force_reference_color
            pygame.draw.circle(self.screen, BLACK,
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size)
            if force_gradient_color > High_grad_col:
                force_gradient_color = High_grad_col
            elif force_gradient_color < Low_grad_col:
                force_gradient_color = Low_grad_col
            pygame.draw.circle(self.screen, [force_gradient_color, force_gradient_color, force_gradient_color],
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size - 1)
            pygame.display.flip()
            self.Does_he_want_out()
            if force > force_lvl:
                pygame.draw.circle(self.screen, col_cal_start,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   fixation_size)
                pygame.display.flip()
                self.trigg_outlet.push_sample(['stim_cal_start_ons'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_ons'] = pylsl.local_clock()
                self.wait_code(Stimulus_length)
                self.permanent_display()
                pygame.display.flip()
                self.trigg_outlet.push_sample(['stim_cal_start_offs'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_offs'] = pylsl.local_clock()
                break
        else:
            self.Does_he_want_out()
            force = between_process_force_list[-1]
            if force <= self.force_level[1] - self.force_margin_f[pr]:
                pygame.draw.circle(self.screen, col_cal_end,
                                   (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                   stim_circle_size)
                pygame.display.flip()
                self.trigg_outlet.push_sample(['stim_cal_end_ons'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_ons'] = pylsl.local_clock()
                self.screen.fill(Screen_Col)
                pygame.display.flip()
                self.wait_code(Stimulus_length)
                self.trigg_outlet.push_sample(['stim_cal_end_offs'])
                self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_end_offs'] = pylsl.local_clock()
                # response window
                self.wait_code(after_response_time, indicator=True, force_condition=force_lvl, pr=pr,
                               foreperiod=foreperiod)
                break













