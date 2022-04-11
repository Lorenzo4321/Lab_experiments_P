import pygame
import pylsl
# class ForceAcq:

class StimuliTask:

    def __init__(self, is_full_screen, Screen_size, Screen_col, fix_col, fix_size, stim_col, stim_size):
        pygame.init()
        if is_full_screen is False:
            self.screen = pygame.display.set_mode(Screen_size, vsync=1)
        else:
            self.screen = pygame.display.set_mode(Screen_size, pygame.FULLSCREEN)
        self.font = pygame.font.SysFont("Arial", 30)
        self.trigg_outlet = ''
        # center of the screen
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx
        # define fixation
        self.fixation_col = fix_col
        self.fixation_size = fix_size
        self.screen_color = Screen_col
        self.screen_fill = self.screen.fill(Screen_col)
        pygame.display.flip()

    def define_stimulus(self):

        pygame.draw.circle(self.screen, self.fixation_col,
                           (self.screen_centery, self.screen_centerx), self.fixation_size)

    def wait_code(self, wait_period):

        timeout_end = pylsl.local_clock() + wait_period
        while pylsl.local_clock() < timeout_end:
            if pylsl.local_clock() > timeout_end:
                break

    def fixation_display(self, stim_length, after_stim_length):

        pygame.event.clear()
        self.wait_code(after_stim_length)
        pygame.draw.circle(self.screen, self.fixation_col,
                           (self.screen_centery, self.screen_centerx), self.fixation_size)
        pygame.display.flip()
        self.wait_code(stim_length)
        self.screen.fill(color=self.screen_color)
        pygame.display.flip()
        self.wait_code(after_stim_length)

