def force_calibration(self, time_delay = force_calibration_green_time):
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
    green_top_border = self.screen_centery + 250 - (force_calibration_green_center*50) - (force_calibration_green_width*50)
    green_bottom_border = self.screen_centery + 250 - (force_calibration_green_center*50) + (force_calibration_green_width*50)
    continue_flag = True
    while continue_flag:
        self.screen.fill(DARK_GREY)
        pygame.draw.rect(self.screen, (0,0,0), [self.screen.get_rect().centerx - 80,
                                             self.screen.get_rect().centery - 255,
                                             160, 510])
        pygame.draw.rect(self.screen, (243,188,61), [self.screen.get_rect().centerx - 75,
                                              self.screen.get_rect().centery - 250,
                                              150, 500])
        pygame.draw.rect(self.screen, (61,243,103), [self.screen.get_rect().centerx - 75,       # Draw Green Area
                                               green_top_border,
                                               150, force_calibration_green_width*100])
        force = between_process_force_list[-1]
        pygame.draw.line(self.screen, RED, (self.screen.get_rect().centerx - 75, self.screen_centery + 250  - (force*50)),
                         (self.screen.get_rect().centerx + 75, self.screen_centery + 250 - (force*50)), width = 2) ##change ot 250
        pygame.display.flip()
        pygame.time.delay(50)
        continue_flag = True

        while continue_flag:
            force = between_proccess_force_list[-1]
            pygame.draw.line(self.screen, RED,
                             (self.screen.get_rect().centerx - 75, self.screen_centery + 180 - (force * 50)),
                             (self.screen.get_rect().centerx + 75, self.screen_centery + 180 - (force * 50)),
                             width=2)  ##change ot 250
            pygame.display.flip()
            pygame.time.delay(80)

            ###this system checks if the force was in the green zone for a period of time.
            if (self.screen_centery + 180 - (force * 50)) < green_top_border and (
                    self.screen_centery + 180 - (force * 50)) > green_top_border - (
                    2 * force_calibration_green_width * 50):
                green_zone_counter.append(1)
                non_green_zone_counter = []
            else:
                non_green_zone_counter.append(1)
            ###if it was in the green zone for a while, break. if it got out of the green zone, restart green zone count
            if len(green_zone_counter) >= force_calibration_green_time:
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

        # ###if it was in the green zone for a while, break. if it got out of the green zone, restart green zone count
        # if pylsl.local_clock() > calibration_end:
        #     self.trigg_outlet.push_sample(['cal_end'])
        #     continue_flag = False

        # ### Exiting if keys are pressed
        # event = pygame.event.get()
        # if len(event) != 0:
        #     if event[-1].type == pygame.KEYDOWN or event[-1].type == pygame.KEYUP:
        #         if event[-1].key == pygame.K_SPACE:
        #             cur_key = "SPACE"
        #             self.trigg_outlet.push_sample(['cal_end'])
        #             continue_flag = False
        #         if event[-1].key == pygame.K_ESCAPE:
        #             continue_flag = False
        #             pygame.display.quit()
        #             pygame.quit()
        #             exit()

