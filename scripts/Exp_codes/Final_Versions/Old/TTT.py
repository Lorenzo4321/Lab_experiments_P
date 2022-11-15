





# permanent display
self.permanent_display()
if not Only_visual:
    # Force calibration start
    self.force_calibration(force_lvl, 1, pr=Pr, foreperiod=Foreperiod)
# first jitter
self.wait_code(PreStim, indicator=indicator, force_condition=force_lvl, pr=Pr)
if not self.redo_trial:
    self.stimuli_display(1)
    self.wait_code(trial_SOA, indicator=indicator, force_condition=force_lvl, pr=Pr)
    if not self.redo_trial:
        self.stimuli_display(2)
        # second jitter
        self.wait_code(1, indicator=indicator, force_condition=force_lvl, pr=Pr)
        if not self.redo_trial:
            self.stimuli_display(3)
            if not Only_visual:
                # Force calibration end
                self.force_calibration(force_lvl, 2, pr=Pr, foreperiod=Foreperiod)
if self.redo_trial:
    self.redo_trial = False
    self.practice_task(condition, indicator)

# permanent display
self.permanent_display()
if not Only_visual:
    # Force calibration start
    self.force_calibration(force_lvl, 1, pr=Pr, foreperiod=Foreperiod)
# first jitter
self.wait_code(PreStim, force_condition=force_lvl, pr=Pr, indicator=indicator)
if not self.redo_trial:
    self.stimuli_display(1)
    self.wait_code(trial_SOA, force_condition=force_lvl, pr=Pr, indicator=indicator)
    if not self.redo_trial:
        self.stimuli_display(2)
        # second jitter
        self.wait_code(PreStim, force_condition=force_lvl, pr=Pr, indicator=indicator)
        if not self.redo_trial:
            self.stimuli_display(3)
            if not Only_visual:
                # Force calibration end
                self.force_calibration(force_lvl, 2, pr=Pr, foreperiod=Foreperiod)


def force_calibration(self, force_lvl, zone, col_cal_start=RED, col_cal_end=LIGHT_LIGHT_GREY, pr=False, foreperiod=0):
    self.permanent_display()
    pygame.event.clear()
    calibration = True
    while calibration:
        force = between_process_force_list[-1]
        force_reference_color = Ref_grad_col
        force_gradient_color = round(Screen_Col[0] - force * ((force_reference_color - Screen_Col[0]) / force_lvl))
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
        calibration = self.Does_he_want_out(manual=True)



force_lvl = self.force_level[1] # static force level

while calibration:
    force = between_process_force_list[-1]
    force_reference_color = Ref_grad_col
    force_gradient_color = round(Screen_Col[0] - force * ((force_reference_color - Screen_Col[0]) / force_lvl))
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
    calibration = self.Does_he_want_out(manual=True)
    if practice_part in [2, 3, 4] and force > force_lvl + 0.2:
        fixation_param = True
        pygame.draw.circle(self.screen, RED,
                           (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                           fixation_size)
        pygame.display.flip()
        self.wait_code(0.2)

        if practice_part in [3, 4]:
            fixation_param = True
            while fixation_param:
                force = between_process_force_list[-1]
                if force >= force_lvl + self.force_margin_f[pr]:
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
                    self.wait_code(0.2)
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    self.wait_code(1)
                    self.screen.fill(Screen_Col)
                    break

                elif force <= force_lvl - self.force_margin_f[pr]:
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=1)
                    clip = pygame.Rect(
                        (0, self.screen_centery, self.screen.get_width(), self.screen.get_height() // 2))
                    self.screen.set_clip(clip)
                    pygame.draw.circle(self.screen, RED,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size)
                    self.screen.set_clip(None)
                    pygame.display.flip()
                    self.wait_code(0.2)
                    self.redo_trial = True
                    self.display_text_on_screen('Redo trial')
                    self.wait_code(1)
                    self.screen.fill(Screen_Col)
                    break



self.permanent_display()
calibration = True
if zone == 1:
    while calibration:
        self.Does_he_want_out()
        if force_lvl == self.force_level[0]:  # NO FORCE
            self.wait_code(0.4)
            break
        else:  # FORCE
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
                break
    # create the stimulus

    pygame.draw.circle(self.screen, col_cal_start,
                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                       fixation_size)
    pygame.display.flip()
    self.trigg_outlet.push_sample(['stim_cal_start_ons'])
    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_ons'] = pylsl.local_clock()
    self.wait_code(fixation_length)  # a little bit longer than a normal stimulus
    self.permanent_display()
    pygame.display.flip()
    self.trigg_outlet.push_sample(['stim_cal_start_offs'])
    self.CSV_df_local.loc[self.total_trial_num, 'stim_cal_start_offs'] = pylsl.local_clock()

else:
    while calibration:
        self.Does_he_want_out()
        force = between_process_force_list[-1]
        if force_lvl == self.force_level[0]:  # NO FORCE
            if force > self.force_margin_nf[pr]:
                break
        else:
            if force <= self.force_level[1] - self.force_margin_f[pr]:
                break
    # create the stimulus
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