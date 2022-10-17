import pygame
import pandas as pd

class Parameters():

    def __init__(self, Full_screen, size):
        self.Full_screen = Full_screen
        self.size = size
        # pygame.init()
        # pygame.mouse.set_visible(False)
        # screen parameters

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
        # self.total_trial_num = 0
        # self.cur_key = ''

    def csv_file(self):
        # CSV file
        self.CSV_df_local = pd.DataFrame()
        self.MVC_CSV = pd.DataFrame()

    def trigg_outlet(self):
        self.trigg_outlet = ''

        # self.redo_trial = False
        #MVC
        # self.subj_MVC = []
        # self.force_level = False
        # self.force_margin_f = False
        # self.force_margin_nf = False
