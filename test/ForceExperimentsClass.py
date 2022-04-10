import pygame
import pylsl


class Parameters:

    # Stimuli parameters
    # Colours
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    BLUE = (0, 0, 255)
    RED = (255, 0, 0)
    YELLOW = (255, 255, 0)
    GREEN = (69, 229, 33)
    GREY = (167, 167, 167)
    DARK_GREY = (105, 105, 105)
    DARK_DARK_GREY = (101, 101, 101)
    LIGHT_BLUE = (0, 255, 255)
    # Position
    stim_color = BLACK
    Screen_Col = DARK_DARK_GREY
    stim_circle_size = 30
    stim_square_size = stim_circle_size * 2
    stim_triangle_size = stim_circle_size * 2
    fixation_size = 3
    fixation_color = RED  # color of fixation point.
    Center = [(200, 425), (250, 425), (250, 375), (200, 375)]

    def __init__(self, full_screen, size, fixation_size):
        '''

        :param size:
        '''
        pygame.init()
        self.font = pygame.font.SysFont("Arial", 30)
        self.trial_info = []
        # screen parameters
        if full_screen is False:
            self.screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.screen = pygame.display.set_mode(size, pygame.FULLSCREEN)
        # Find the center of the screen
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx
        self.fixation_size = fixation_size


class Display(Parameters):

    def fixation_display(self):
        '''
        Displays a fixation dot.
        :param color: tuple, color (default defined in the beggining of the code)
        :param size: int, size (default defined in the beggining of the code)
        :param time: int, time of display (default defined in the beggining of the code).
        :return:
        '''
        pygame.event.clear()
        self.screen.fill()
        pygame.display.flip()
        self.CSV_df_local.loc[self.total_trial_num, 'Fix_start'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['fix_start'])
        pygame.draw.circle(self.screen, color, (self.screen.get_rect().centerx, self.screen.get_rect().centery), size)
        pygame.display.flip()
        self.wait_code()
        self.screen.fill()
        pygame.display.flip()
        self.CSV_df_local.loc[self.total_trial_num, 'Fix_end'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['fix_end'])


    def response_display(self):
        '''
        Displays the stimuli on screen.
        :param color: tuple, color of stimuli
        :return:
        '''
        pygame.event.clear()
        self.wait_code()
        self.CSV_df_local.loc[self.total_trial_num, 'wind_end'] = pylsl.local_clock()
        self.trigg_outlet.push_sample(['wind_end'])








