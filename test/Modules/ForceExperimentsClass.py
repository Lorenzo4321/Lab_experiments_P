import pygame


class ForceExperimentsClass:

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


class Parameters:

    def __init__(self):
        pygame.init()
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

    def screen_def(self):
        self.screen = pygame.display.set_mode()


class Motumbo:
    def __init__(self):
        # Position
        stim_color = BLACK
        Screen_Col = DARK_DARK_GREY
        stim_circle_size = 30
        stim_square_size = stim_circle_size * 2
        stim_triangle_size = stim_circle_size * 2
        fixation_size = 3
        fixation_color = RED  # color of fixation point.
        Center = [(200, 425), (250, 425), (250, 375), (200, 375)]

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

   def exp_instruction(self):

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






