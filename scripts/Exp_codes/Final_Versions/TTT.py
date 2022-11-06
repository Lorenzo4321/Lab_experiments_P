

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













