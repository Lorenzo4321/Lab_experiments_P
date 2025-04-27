# External packages
import multiprocessing
import os
import random
import socket
import sys
import time
import tkinter as tk
from sys import exit
from tkinter import messagebox
import arabic_reshaper
import nidaqmx
import numpy
import numpy as np
import pandas as pd
import pygame
import pylsl
from bidi.algorithm import get_display
from nidaqmx.constants import TerminalConfiguration, AcquisitionType
from pygame.freetype import Font

at_lab = True
Display2_pc = True
EEG_laptop = True

# Visualize only visual task and collect the markers
Only_visual = False
Save_files = True

# Paths programs needed
LabRecorder_path = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\scripts" \
                   r"\LabRec\LabRecorder_Disp2_BisectEmg.lnk"
Keyboard_path = r"c:\Users\owner\Documents\Experiments\labstreaminglayer_FINAL\Apps\Input-1.15.0-Win_amd64\Input\Keyboard.exe"
csv_output_local_BIS = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2" \
                   r"\BisectEmg\CSV\\"
csv_output_local_LP = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2" \
                   r"\LP_Emg\CSV\\"
csv_output_DataAyelet = r"r:\Experiments\TIMECODE_WP1p3\Datasets\BisectEmg\Main\CSV\\"

if Only_visual is False:
    from GUI6_FINAL import App, name, number, lang

# Choose the modality
Exp_LP_mood = True
Instructions = True
MVC_mood = True
Ref_BIS_mood = True
Prac_BIS_mood = True
Exp_BIS_mood = True

if Only_visual is True:
    MVC_mood = False

# Screen
Full_screen = True
WIDTH = 1400
HEIGHT = 700
size = WIDTH, HEIGHT

# Stimuli parameters
# Colours
BLACK = (0, 0, 0)
WHITE = (200, 200, 200)
WHITE_2 = (170, 170, 170)
RED = (255, 0, 0)
DARK_GREEN = (1, 50, 32)
LIME_GREEN = (50, 205, 50)
CELADON_GREEN = (175, 225, 175)
FERN_GREEN = (79, 121, 66)
HUNTER_GREEN = (53, 94, 59)
GREY = (167, 167, 167)
LIGHT_GREY = (120, 120, 120)
LIGHT_LIGHT_GREY = (160, 160, 160)
DARK_GREY = (50, 50, 50)
SILVER = (192, 192, 192)

# Position
Screen_Col = LIGHT_GREY
text_color = BLACK
stim_circle_size = 45

Center = [(200, 425), (250, 425), (250, 375), (200, 375)]
# Permanent colour
Permanent_color = BLACK

after_response_time = 0.4

# Choose the jitter
# for references
jit_Ref = 0.4
# for prestim gap
jit_low_PreStim = 0
jit_high_PreStim = 0
# for ITI gap
jit_low_ITI = 0
jit_high_ITI = 0

#######################
##### IMPORTANT  ######
# La Presse Interval (in seconds)
# trial_SOA_LP = 120 # EXP
trial_SOA_LP = 2

'''
#####################################
#### IMPORTANT PARAMETERS  #####
###########################
'''
# MVC parameters
# nr_MVC = 3 # EXP
nr_MVC = 1
# MVC_window = 3 # EXP
MVC_window = 0.5
# Number of trials in the second last part of the practice
# trial_pr_comp = 4 # EXP
trial_pr_comp = 1
# the time window in which a response is possible
response_window = 5

#######################
# Experiment parameters (always an even number)
# N_blocks = 20 # EXP
N_blocks = 2

# interval_rep_REF = 3 # EXP
interval_rep_REF = 1
# interval_rep_PR = 8 # EXP
interval_rep_PR = 2
# interval_rep = 2 # EXP
interval_rep = 2

# seconds to wait before restart each block (increase with the experiment) - Not need
# Wait_blocks = 10 # EXP
Wait_blocks = 0.5

# Array for the bisection task
interval_array_REF = [0.9]
# interval_array = [0.55, 0.65, 0.75, 0.85, 0.95, 1.05, 1.15, 1.25] # EXP
interval_array = [0.85, 0.95]

# Experimental arrays
intervals_pool_REF = []
intervals_pool = []
intervals_pool_PR = []
Pre_stim_ITI_REF = []
Pre_stim_ITI_PR = []
Pre_stim_ITI = []
Gap_ITI_REF = []
Gap_ITI_PR = []
Gap_ITI = []
nr_blocks = []
Subj_resp = []


def pool_creation():
    global intervals_pool_REF
    global intervals_pool_PR
    global Pre_stim_ITI_REF
    global Pre_stim_ITI_PR
    global Pre_stim_ITI
    global Gap_ITI_REF
    global Gap_ITI_PR
    global Gap_ITI
    global intervals_pool
    global nr_blocks

    for n in range(3):
        if n == 0:
            ''' PRACTICE '''
            intervals = interval_array_REF
            nr_intervals_block = interval_rep_REF  # DO NOT CHANGE IT
            nr_blocks = 1  # ONLY ODD NUMBERS
        elif n == 1:
            intervals = interval_array
            nr_intervals_block = interval_rep_PR  # DO NOT CHANGE IT
            nr_blocks = 1  # ONLY ODD NUMBERS
        else:
            ''' REAL EXPERIMENT '''
            intervals = interval_array
            nr_intervals_block = interval_rep  # DO NOT CHANGE IT
            '''
            # IMPORTANT: if you use the block force condition, the numbers of blocks must be even number,
            # and half of the tot nr that you want
            # IMPORTANT: if you use the block force condition, the nr_intervals_block must be the double
            # of the number that you want
            '''
            nr_blocks = N_blocks  # ONLY ODD NUMBERS

        if n == 0:
            ''' REFERENCES '''
            intervals_pool_REF = np.full((1, nr_intervals_block), intervals[0])
            Pre_stim_ITI_REF = np.random.uniform(jit_Ref, jit_Ref,
                                                 nr_blocks * intervals_pool_REF.shape[1])
            Pre_stim_ITI_REF = np.reshape(Pre_stim_ITI_REF, (nr_blocks, intervals_pool_REF.shape[1]))
            Gap_ITI_REF = np.random.uniform(jit_Ref, jit_Ref, nr_blocks * intervals_pool_REF.shape[1])
            Gap_ITI_REF = np.reshape(Gap_ITI_REF, (nr_blocks, intervals_pool_REF.shape[1]))

        elif n == 1:
            ''' PRACTICE '''
            # intervals_pool_short = np.full((1, nr_intervals_block), intervals[0]) # EXP
            intervals_pool_short = np.full((1, nr_intervals_block), intervals[0])
            # intervals_pool_long = np.full((1, nr_intervals_block), intervals[7]) # EXP
            intervals_pool_long = np.full((1, nr_intervals_block), intervals[1])

            intervals_pool_PR = np.hstack((intervals_pool_short,
                                           intervals_pool_long))

            intervals_pool_PR = np.repeat(intervals_pool_PR, nr_blocks, axis=0)
            rng = np.random.default_rng()
            intervals_pool_PR = rng.permuted(intervals_pool_PR, axis=1)
            Pre_stim_ITI_PR = np.random.uniform(jit_low_PreStim, jit_high_PreStim,
                                                nr_blocks * intervals_pool_PR.shape[1])
            Pre_stim_ITI_PR = np.reshape(Pre_stim_ITI_PR, (nr_blocks, intervals_pool_PR.shape[1]))
            Gap_ITI_PR = np.random.uniform(jit_low_ITI, jit_high_ITI, nr_blocks * intervals_pool_PR.shape[1])
            Gap_ITI_PR = np.reshape(Gap_ITI_PR, (nr_blocks, intervals_pool_PR.shape[1]))

        else:
            ''' REAL EXPERIMENT '''
            intervals_pool_1 = np.full((1, nr_intervals_block), intervals[0])
            intervals_pool_2 = np.full((1, nr_intervals_block), intervals[1])
            # intervals_pool_3 = np.full((1, nr_intervals_block), intervals[2])
            # intervals_pool_4 = np.full((1, nr_intervals_block), intervals[3])
            # intervals_pool_5 = np.full((1, nr_intervals_block), intervals[4])
            # intervals_pool_6 = np.full((1, nr_intervals_block), intervals[5])
            # intervals_pool_7 = np.full((1, nr_intervals_block), intervals[6])
            # intervals_pool_8 = np.full((1, nr_intervals_block), intervals[7])

            # EXP version
            # intervals_pool = np.hstack((intervals_pool_1,
            #                             intervals_pool_2,
            #                             intervals_pool_3,
            #                             intervals_pool_4,
            #                             intervals_pool_5,
            #                             intervals_pool_6,
            #                             intervals_pool_7,
            #                             intervals_pool_8))

            # Short version
            intervals_pool = np.hstack((intervals_pool_1,
                                        intervals_pool_2))

            intervals_pool = np.repeat(intervals_pool, nr_blocks, axis=0)
            rng = np.random.default_rng()
            intervals_pool = rng.permuted(intervals_pool, axis=1)
            Pre_stim_ITI = np.random.uniform(jit_low_PreStim, jit_high_PreStim, nr_blocks * intervals_pool.shape[1])
            Pre_stim_ITI = np.reshape(Pre_stim_ITI, (nr_blocks, intervals_pool.shape[1]))
            Gap_ITI = np.random.uniform(jit_low_ITI, jit_high_ITI, nr_blocks * intervals_pool.shape[1])
            Gap_ITI = np.reshape(Gap_ITI, (nr_blocks, intervals_pool.shape[1]))


class BisectionTask(object):

    def __init__(self):
        pygame.init()
        pygame.mouse.set_visible(False)
        # screen parameters
        if Full_screen is False:
            self.screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

        # self.font = pygame.font.SysFont("Georgia", 34)
        self.font = pygame.font.Font("arial.ttf", 35)  # Font style from your system
        self.total_trial_num = 0
        self.trigg_outlet = trigg_outlet
        # experiments parameters
        self.screen_centery = self.screen.get_rect().centery
        self.screen_centerx = self.screen.get_rect().centerx
        self.screen_centerx = self.screen.get_rect().centerx
        self.new_clock = 0
        # CSV files (one for each experiment)
        self.CSV_df_local_LP = pd.DataFrame()
        self.CSV_df_local_BIS = pd.DataFrame()
        self.MVC_CSV = pd.DataFrame()
        self.redo_trial = False
        self.isTrial = False
        # self.lang_inst_var = lang_inst_var

    """ BASE SCREENS """

    def display_text_on_screen(self, text_str='', text_str_2='', text_str_3='', text_str_4='', text_str_5=''):

        self.screen.fill(Screen_Col)
        pygame.display.update()

        reshaped_text = arabic_reshaper.reshape(text_str)  # Reshape text for proper display
        bidi_text = get_display(reshaped_text)  # Apply BiDi for correct order
        # print(reshaped_text)

        text = self.font.render(bidi_text, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery - 70
        self.screen.blit(text, textrect)

        reshaped_text = arabic_reshaper.reshape(text_str_2)  # Reshape text for proper display
        bidi_text_2 = get_display(reshaped_text)  # Apply BiDi for correct order

        text = self.font.render(bidi_text_2, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery
        self.screen.blit(text, textrect)

        reshaped_text = arabic_reshaper.reshape(text_str_3)  # Reshape text for proper display
        bidi_text_3 = get_display(reshaped_text)  # Apply BiDi for correct order

        text = self.font.render(bidi_text_3, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 70
        self.screen.blit(text, textrect)

        reshaped_text = arabic_reshaper.reshape(text_str_4)  # Reshape text for proper display
        bidi_text_4 = get_display(reshaped_text)  # Apply BiDi for correct order

        text = self.font.render(bidi_text_4, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 140
        self.screen.blit(text, textrect)

        reshaped_text = arabic_reshaper.reshape(text_str_5)  # Reshape text for proper display
        bidi_text_5 = get_display(reshaped_text)  # Apply BiDi for correct order

        text = self.font.render(bidi_text_5, True, text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 250
        self.screen.blit(text, textrect)

        pygame.display.flip()

    def wait_for_press(self):

        """
        Wait until a key is pressed
        """
        pygame.event.clear()
        continue_flag = True
        while continue_flag:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    # if isTrial is False:
                    if event.key == pygame.K_SPACE:
                        continue_flag = False
                        pygame.event.clear()
                        break
                    elif event.key == pygame.K_ESCAPE:
                        # create CSV
                        if not Only_visual:
                            Experiment.CSV_df_local.to_csv(
                                csv_output_local_BIS + str(name[0]) + '_' + str(number[0]) + '.csv', index=False)
                        # End of the experiment
                        pygame.display.quit()
                        pygame.quit()
                        # close the stream
                        if not Only_visual:
                            if not EEG_laptop:
                                # close the process
                                Ni_collect_process.terminate()
                            if app.LabRecorder_var != 0:
                                s.sendall(b"stop\n")
                                os.system("taskkill /f /im LabRecorder.exe")
                            if app.Keyboard_var != 0:
                                os.system("taskkill /f /im Keyboard.exe")
                        exit()
                    elif event.key == pygame.K_s or event.key == pygame.K_l:
                        continue_flag = False
                        pygame.event.clear()
                        break

    """ 
    %%%%%%%%%%%%%%%%%%%%%%%
    INSTRUCTIONS 
    %%%%%%%%%%%%%%%%%%%%%%
    """

    """ 
    %%%% LA PRESSE %%%
    """

    def opening_exp_1(self, lang):

        if lang[0] == 'E':
            self.display_text_on_screen(text_str='Hello and welcome to our experiments!',
                                        text_str_5='Wait for the experimenter!')
            self.wait_for_press()
        elif lang[0] == 'H':
            self.display_text_on_screen(text_str='שלום וברוכים הבאים לניסוי שלנו!!!',
                                        text_str_3='חכה לנסיין!')
            self.wait_for_press()
        elif lang[0] == 'A':
            self.display_text_on_screen(text_str="مرحبًا بكم في تجربتنا!!!",
                                        text_str_3='انتظر المُجرِّب!')
            self.wait_for_press()

    def exp_instructions_1(self):

        if lang[0] == 'E':
            self.display_text_on_screen(
                text_str='This is a simple and relaxing experiment.',
                text_str_2='The instructions are in the next page.',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='1) Maintain the fixation on the screen during all the period of the experiment.',
                text_str_2='2) What you can do is to grip with your RIGHT index finger and thumb a specific object.',
                text_str_3='3) Feel free to press whenever you want and with the intensity that you like.',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='Wait for the experimenter to go out from the room.',
                text_str_2='The experiment will start after the next screen.',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(text_str='Ready?',
                                        text_str_5='To continue, press SPACE')
            self.wait_for_press()
        elif lang[0] == 'H':
            self.display_text_on_screen(
                text_str='זהו ניסוי פשוט ומרגיע.',
                text_str_2='ההוראות נמצאות בעמוד הבא.',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='1) שמור על ריכוז במסך לאורך כל תקופת הניסוי.',
                text_str_2='2) מה שאתה יכול לעשות זה לאחוז בחפץ לידך עם האגודל והאצבע הימנית שלך.',
                text_str_3='3)תוכל ללחוץ בכל רגע שתרצה ובעוצמה שמתאימה לך.',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='חכה שהנסיין ייצא מהחדר.',
                text_str_2='הניסוי יתחיל אחרי המסך הבא.',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(text_str='מוכן \ מוכנה?',
                                        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
        elif lang[0] == 'A':
            self.display_text_on_screen(
                text_str='هذه تجربة خفيفة وممتعة.',
                text_str_2='التعليمات موجودة في الصفحة التالية.',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='1) حافظ على التركيز على الشاشة طوال فترة التجربة.',
                text_str_2='2)يمكنك القيام بذلك عن طريق إمساك جسم معين بإصبعك السبابة والإبهام من اليد اليمنى.',
                text_str_3='3) لا تتردد في الضغط متى شئت وبالقوة التي تفضلها.',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='انتظر حتى يغادر المجرب الغرفة.',
                text_str_2='ستبدأ التجربة بعد الشاشة التالية.',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(text_str='جاهز\ة؟',
                                        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
    def time_estimate_display(self):

        if lang[0] == 'E':
            self.display_text_on_screen(text_str='How long was the time period between the two red circles?',
                                        text_str_5='Wait for the experimenter!')
            self.wait_for_press()
        elif lang[0] == 'H':
            self.display_text_on_screen(text_str='כמה זמן נמשך פרק הזמן בין שני המעגלים האדומים?',
                                        text_str_5='חכה לנסיין!')
            self.wait_for_press()
        elif lang[0] == 'A':
            self.display_text_on_screen(text_str='كم كانت مدة الفترة الزمنية بين الدائرتين الحمراوين?',
                                        text_str_5='انتظر المجرب!')
            self.wait_for_press()

    def end_instructions_1(self):

        if lang[0] == 'E':
            self.display_text_on_screen(
                text_str='Good! You finished the first experiment',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
        elif lang[0] == 'H':
            self.display_text_on_screen(
                text_str='מעולה! סיימת את הניסוי הראשון.',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
        elif lang[0] == 'A':
            self.display_text_on_screen(
                text_str='رائع! لقد أنهيت التجربة الأولى.',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()

    """ 
    %%%% BISECT EMG %%%
    """

    def opening_exp_2(self):

        if lang[0] == 'E':
            self.display_text_on_screen(text_str='Now we will start with the second experiment.',
                                        text_str_5='To continue, press SPACE')
            self.wait_for_press()
        elif lang[0] == 'H':
            self.display_text_on_screen(text_str='עכשיו נתחיל עם הניסוי השני.',
                                        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
        elif lang[0] == 'A':
            self.display_text_on_screen(text_str='الآن سنبدأ بالتجربة الثانية.',
                                        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
    def MVC_instructions(self):

        if lang[0] == 'E':
            self.display_text_on_screen(
                text_str='In this part, I will calculate your maximum voluntary contraction (MVC).',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='You will a screen with the word "READY?" followed by a word "PRESS!".',
                text_str_2='When you see the word "PRESS!", you must grip AS HARD AS you can the small plastic cube.',
                text_str_3='Grip until you see the word "PRESS!" disappearing from the screen.',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='After that, you will have 7 second of a relaxation and a new trial will start.',
                text_str_2='You will perform 3 trials in total.',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='Remember, press for all the period the word will appear on the screen.',
                text_str_5='To start the test, press SPACE')
            self.wait_for_press()
        elif lang[0] == 'H':
            self.display_text_on_screen(text_str='בחלק זה, נחשב את הכיווץ הרצוני המקסימלי שלך (MVC).',
                                        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(text_str='תראה מסך עם המילה "READY?" ולאחריה המילה "PRESS!"',
                                        text_str_2='כאשר אתה רואה את המילה "PRESS!", עליך ללחוץ בכוח מרבי על הקובייה הפלסטית הקטנה.',
                                        text_str_3='לחץ עד שתראה את המילה "PRESS!" נעלמת מהמסך.',
                                        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='לאחר מכן, תהיה לך 7 שניות של הרפיה ואז יתחיל ניסוי חדש.',
                text_str_2='עליך לבצע 3 ניסויים בסך הכול.',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(text_str='זכור, לחץ כל הזמן שהמילה מופיעה על המסך.',
                                        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
        elif lang[0] == 'A':
            self.display_text_on_screen(text_str='في هذا الجزء، سنقوم بحساب الحد الأقصى لانقباضك الإرادي (MVC).',
                                        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(text_str='ستظهر امامك شاشة تحتوي على كلمة "READY?" تتبعها كلمة "PRESS!".',
                                        text_str_2='عندما ترى كلمة "PRESS!"، يجب أن تمسك المكعب البلاستيكي الصغير بأقصى قوة ممكنة.',
                                        text_str_3='اضغط بيدك حتى تختفي كلمة "PRESS!" من الشاشة.',
                                        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='بعد ذلك، سيكون لديك 7 ثوانٍ من الاسترخاء، ثم سيبدأ اختبار جديد.',
                text_str_2='سوف تقوم باجراء 3 اختبارات في المجموع',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(text_str='تذكر، اضغط طوال المدة التي ستظهر فيها الكلمة على الشاشة.',
                                        text_str_5='لبدء الاختبار اضغط SPACE')
            self.wait_for_press()

    def practice_inst(self, practice_part):

        if lang[0] == 'E':
            if practice_part == 1:
                self.display_text_on_screen(text_str='Great! now we will start with a short practice.',
                                            text_str_5='To continue, press SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='Now you will see a sequence of THICK BLACK CIRCLES separates by gap periods.',
                    text_str_2='What you have to do is to look at them and try to memorize HOW LONG do they last on the screen.',
                    text_str_3='They are the reference circles, and will be important afterwards.',
                    text_str_5='To continue, press SPACE')
                self.wait_for_press()
            if practice_part == 2:
                self.display_text_on_screen(text_str='Perfect!',
                                            text_str_2='Now we will continue with the second part of the practice',
                                            text_str_5='To continue, press SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='Lay down your index fingers on the red and green buttons.',
                    text_str_2='At the start of every trial you will see a fixation cross for a brief amount of time.',
                    text_str_3='After the fixation cross, press both the buttons down.',
                    text_str_4='IMPORTANT: The trial will start in the moment you press the buttons.',
                    text_str_5='To continue, press SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='When you start pressing, you will see a BLACK CIRCLE appearing on the screen.',
                    text_str_2='IMPORTANT: DO NOT release the buttons now (continuous pressing).',
                    text_str_5='To continue, press SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='At a certain moment, the THICK BLACK CIRCLE will switch color in GREEN, and disappear.',
                    text_str_2='At this point you must give a response, releasing ONLY ONE of the buttons.',
                    text_str_5='To continue, press SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='Release the GREEN button if the circle on the screen was SHORTER than the references circles.',
                    text_str_2='Release the RED button if the circle on the screen was LONGER than the references circles.',
                    text_str_3='After the first finger release (the response), you will release also the other one.',
                    text_str_5='To continue, press SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='After your response, you will see a word on the screen, representing your feedback',
                    text_str_2='In case of a mistake, you will see the word "WRONG", followed by the right answer',
                    text_str_3='Otherwise, you will see the word "CORRECT".',
                    text_str_5='To continue, press SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='IMPORTANT!',
                    text_str_2='1) you will have to maintain the buttons pressed until the response (otherwise, repeat the trial).',
                    text_str_3='2) start pressing while the word "PRESS" is still on the screen.',
                    text_str_5='To continue, press SPACE')
                self.wait_for_press()
                self.display_text_on_screen(text_str='Ready?',
                                            text_str_5='To continue, press SPACE')
                self.wait_for_press()
            if practice_part == 3:
                self.display_text_on_screen(
                    text_str='Nice, you are in the middle of the experiment!',
                    text_str_2='Now we will repeat a short practice, before proceeding with the next half of the experiment.',
                    text_str_3='This means that now you will see again the feedbacks of your responses',
                    text_str_5='To continue, press SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='After your response, you will see a word on the screen, representing your feedback',
                    text_str_2='In case of a mistake, you will see the word "WRONG", followed by the right answer',
                    text_str_3='Otherwise, you will see the word "CORRECT".',
                    text_str_5='To continue, press SPACE')
                self.wait_for_press()
                self.display_text_on_screen(text_str='Ready?',
                                            text_str_5='To continue, press SPACE')
                self.wait_for_press()
        elif lang[0] == 'H':
            if practice_part == 1:
                self.display_text_on_screen(text_str='מעולה! עכשיו נתחיל עם תרגול קצר.',
                                            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='עכשיו תראה רצף של עיגולים שחורים עבים המופרדים על ידי תקופות הפסקה.',
                    text_str_2='מה שעליך לעשות הוא להסתכל עליהם ולנסות לזכור כמה זמן הם נשארים על המסך.',
                    text_str_3='אלה הם עיגולי הייחוס, והם יהיו חשובים לאחר מכן.',
                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
            if practice_part == 2:
                self.display_text_on_screen(text_str='מעולה!',
                                            text_str_2='עכשיו נמשיך עם החלק השני של התרגול.',
                                            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='הנח את אצבעות האצבע שלך על הלחצנים המסומנים.',
                    text_str_2='בתחילת כל ניסוי תראה צלב קיבוע למשך זמן קצר.',
                    text_str_3='לאחר צלב הקיבוע, לחץ על שני הכפתורים.',
                    text_str_4='חשוב: הניסוי יתחיל ברגע שתלחץ על הכפתורים.',
                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='כאשר תתחיל ללחוץ, תראה עיגול שחור מופיע על המסך.',
                    text_str_2='חשוב: אין לשחרר את הכפתורים עכשיו (לחיצה רצופה).',
                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='ברגע מסוים, העיגול השחור העבה ייעלם.',
                    text_str_2='בשלב זה עליך לתת תשובה על ידי שחרור רק של אחד מהכפתורים.',
                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='שחרר את הכפתור הירוק אם העיגול על המסך היה קצר יותר מעיגולי הייחוס.',
                    text_str_2='שחרר את הכפתור האדום אם העיגול על המסך היה ארוך יותר מעיגולי הייחוס.',
                    text_str_3='לאחר שחרור האצבע הראשון (התשובה), עליך לשחרר גם את האצבע השנייה.',
                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='לאחר התשובה שלך, תראה מילה על המסך המייצגת את המשוב שלך.',
                    text_str_2='במקרה של טעות, תראה את המילה "WRONG", ולאחריה את התשובה הנכונה.',
                    text_str_3='אחרת, תראה את המילה "CORRECT".',
                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='חשוב!',
                    text_str_2='1) עליך לשמור על הכפתורים לחוצים עד לקבלת התשובה (אחרת, תחזור על הניסוי).',
                    text_str_3='2) התחל בלחיצה בעוד המילה "PRESS" עדיין מופיעה על המסך.',
                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
                self.display_text_on_screen(text_str='מוכן \ מוכנה?',
                                            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
            if practice_part == 3:
                self.display_text_on_screen(
                    text_str='נחמד, אתה באמצע הניסוי!',
                    text_str_2='עכשיו נחזור על תרגול קצר לפני שנמשיך למחצית השנייה של הניסוי.',
                    text_str_3='זה אומר שעכשיו תראה שוב את המשובים לתגובות שלך',
                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='לאחר תגובתך, תראה מילה על המסך שמייצגת את המשוב שלך.',
                    text_str_2='במקרה של טעות, תראה את המילה "WRONG", ולאחריה את התשובה הנכונה.',
                    text_str_3='אחרת, תראה את המילה "CORRECT".',
                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()
                self.display_text_on_screen(text_str='מוכן \ מוכנה?',
                                            text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                self.wait_for_press()

        elif lang[0] == 'A':
            if practice_part == 1:
                self.display_text_on_screen(text_str='رائع! الان سنبدأ بتمرين قصير',
                                            text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='سترى الآن سلسلة من الدوائر السوداء المفصولة بفوارق زمنية',
                    text_str_2='ما عليك فعله هو النظر إليها ومحاولة حفظ كم من الوقت تبقى هذه الدوائر على الشاشة',
                    text_str_3='إنها الدوائر المرجعية، وستكون مهمة فيما بعد.',
                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
            if practice_part == 2:
                self.display_text_on_screen(text_str='رائع!',
                                            text_str_2='الآن سنستمر في الجزء الثاني من التمرين.',
                                            text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='ضع كل من أصابع السبابة على الأزرار الملونة.',
                    text_str_2='في بداية كل اختبار، ستشاهد علامة + فاصلة لفترة قصيرة من الوقت.',
                    text_str_3='بعد علامة + الفاصلة، اضغط كلا الزرين.',
                    text_str_4='مهم: سيبدأ الاختبار في اللحظة التي تضغط فيها على الأزرار',
                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='عند البدء في الضغط، ستظهر دائرة سوداء على الشاشة.',
                    text_str_2='مهم: لا ترفع أصابعك عن الأزرار الآن (اضغط باستمرار).',
                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='في لحظة معينة، ستختفي الدائرة السوداء السميكة.',
                    text_str_2='في هذه اللحظة يجب أن تستجيب بترك زر واحد فقط.',
                    text_str_5='لللمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='اترك الزر الاخضر إذا كانت الدائرة على الشاشة أقصر من الدوائر المرجعية.',
                    text_str_2='اترك الزر الاحمر إذا كانت الدائرة على الشاشة أطول من الدوائر المرجعية.',
                    text_str_3='بعد إطلاق الإصبع الأول (الاستجابة)، ستطلق أيضًا الإصبع الآخر.',
                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='بعد استجابتك، سترى كلمة على الشاشة، تدل على ادائك.',
                    text_str_2='في حالة حدوث خطأ، سترى الكلمة WRONG، ومن ثم سترى الإجابة الصحيحة الفعلية.',
                    text_str_3='خلاف ذلك، سترى الكلمة CORRECT',
                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='مهم!',
                    text_str_2='1) يجب عليك الحفاظ على الضغط على الأزرار حتى الاستجابة (وإلا، أعد المحاولة).',
                    text_str_3='2) ابدأ بالضغط بينما تكون الكلمة "PRESS" لا تزال على الشاشة.',
                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
                self.display_text_on_screen(text_str='جاهز\ة؟',
                                            text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
            if practice_part == 3:
                self.display_text_on_screen(
                    text_str='جيد، أنت الآن في منتصف التجربة!',
                    text_str_2='والآن سنكرر تمرينًا قصيرًا قبل المضي قدمًا في النصف الثاني من التجربة.',
                    text_str_3='هذا يعني أنك سترى الآن مرة أخرى ملاحظات حول استجاباتك.',
                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
                self.display_text_on_screen(
                    text_str='بعد استجابتك، ستظهر كلمة على الشاشة تمثل ملاحظاتك.',
                    text_str_2='في حالة حدوث خطأ، سترى الكلمة WRONG، ومن ثم سترى الإجابة الصحيحة الفعلية.',
                    text_str_3='خلاف ذلك، سترى الكلمة CORRECT.',
                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()
                self.display_text_on_screen(text_str='جاهز\ة؟',
                                            text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
                self.wait_for_press()

        '''
        ########################
        Experiment instructions
        ########################
        '''

    def exp_instructions_2(self):

        if lang[0] == 'E':
            self.display_text_on_screen(
                text_str='WONDERFUL!',
                text_str_2='You are ready for the main part!',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='Now you will perform the same trials you did before.',
                text_str_2='However, now you will not have feedbacks at the end of each trial (CORRECT/WRONG).',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='The experiment trials will be divided in different blocks.',
                text_str_2='At the start of each block you will have the same references to memorize.',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='Between the blocks, you will have breaks.',
                text_str_2='You cannot restart a new block of trials before 15 sec from the previous one.',
                text_str_3='After 15 secs, you can restart automatically a new block pressing SPACE.',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='The last 2 important points:',
                text_str_2='1) Try TO NOT COUNT during the trials, or to not use other strategies (ex. tapping with your '
                           'feet or with the other hand).',
                text_str_3='2) Leave your arms on the armrests within the block period. You can rest it during the breaks.',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='You can call the experimenter in every moment during the experiment.',
                text_str_5='To continue, press SPACE')
            self.wait_for_press()
            self.display_text_on_screen(text_str='Ready?',
                                        text_str_5='To continue, press SPACE')
            self.wait_for_press()
        elif lang[0] == 'H':
            self.display_text_on_screen(
                text_str='נפלא!',
                text_str_2='אתה מוכן לחלק העיקרי!',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='עכשיו תבצע את אותם ניסויים שעשית קודם.',
                text_str_2='אולם, עכשיו לא יהיו לך משובים בסוף כל ניסוי (CORRECT/WRONG).',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='הניסויים יתחלקו לבלוקים שונים.',
                text_str_2='בתחילת כל בלוק יהיה לך אותו ייחוס שהופיע בהתחלה כדי לשנן',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='בין הבלוקים יהיו לך הפסקות.',
                text_str_2='אינך יכול להתחיל בלוק ניסויים חדש לפני שיעברו 15 שניות מהבלוק הקודם.',
                text_str_3='לאחר 15 שניות, תוכל להתחיל מחדש בלוק חדש של ניסויים על ידי לחיצה על המקש הרווח SPACE.',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='שתי נקודות אחרונות חשובות:',
                text_str_2='1) נסה לא לספור במהלך הניסויים, או לא להשתמש באסטרטגיות אחרות (לדוגמה, לתופף עם הרגליים או עם היד השנייה).',
                text_str_3='2) השאר את ידיך על ידיות הכיסא בתוך תקופת הבלוק. תוכל לנוח במהלך ההפסקות.',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='אתה יכול לקרוא לנסיין בכל רגע במהלך הניסוי.',
                text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
            self.display_text_on_screen(text_str='מוכן \ מוכנה?',
                                        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            self.wait_for_press()
        elif lang[0] == 'A':
            self.display_text_on_screen(
                text_str='رائع!',
                text_str_2='أنت مستعد الآن للجزء الرئيسي!',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='الآن ستؤدي نفس الاختبارات التي قمت بها من قبل',
                text_str_2='لكن، الآن لن تحصل على ملاحظات في نهاية كل اختبار (CORRECT/WRONG).',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='سيتم تقسيم الاختبارات في التجربة إلى مجموعات منفصلة (Blocks).',
                text_str_2='في بداية كل مجموعة (Block)، ستظهر لديك مرة أخرى نفس المراجع الأساسية لتذكرها.',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='بين المجموعات (Blocks)، ستحصل على فترات راحة.',
                text_str_2='لا يمكنك بدء مجموعة (Block) جديدة من الاختبارات قبل مرور 15 ثانية من المجموعة (Block) السابقة.',
                text_str_3='بعد مرور 15 ثانية، يمكنك بدء مجموعة جديدة تلقائيًا بالضغط على مفتاح المسافة SPACE.',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='النقطتان المهمتان الأخيرتان:',
                text_str_2='1) حاول ألا تعدّ أثناء الاختبارات، أو ان تستخدم استراتيجيات أخرى (مثل النقر بأقدامك أو باستخدام اليد الأخرى).',
                text_str_3='2) اترك ذراعيك بشكل ثابت على مساند الذراعين خلال فترة كل مجموعة (Block). يمكنك الاستراحة خلال فترات الراحة.',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(
                text_str='يمكنك استدعاء المجرب في أي لحظة خلال التجربة.',
                text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()
            self.display_text_on_screen(text_str='جاهز\ة؟',
                                        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            self.wait_for_press()

    def does_he_want_out(self, manual=False):
        """
        Checks last pygame events to see if ESCAPE button was presses.
        if so, moves to the exit screen.
        """
        flag = True
        if not manual:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        # Trigger for the end of the experiment
                        trigg_outlet.push_sample(['Exp_end'])
                        # create CSV
                        Experiment.CSV_df_local.to_csv(
                            csv_output_local_BIS + str(name[0]) + '_' + str(number[0]) + '.csv', index=False)
                        # End of the experiment
                        pygame.display.quit()
                        pygame.quit()
                        # close the stream
                        if not Only_visual and not EEG_laptop:
                            if not Only_visual:
                                if not EEG_laptop:
                                    # close the process
                                    Ni_collect_process.terminate()
                                if app.LabRecorder_var != 0:
                                    s.sendall(b"stop\n")
                                    os.system("taskkill /f /im LabRecorder.exe")
                                if app.Keyboard_var != 0:
                                    os.system("taskkill /f /im Keyboard.exe")
                        exit()
                    # quit()
        else:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_e:
                        flag = False

            return flag

    """ MVC DEFINITIONS """

    def mvc_trial(self, mcv_trial_num):
        self.does_he_want_out()
        self.MVC_CSV.loc[mcv_trial_num, 'Trial'] = str(mcv_trial_num + 1)
        self.display_text_on_screen(text_str='Ready?')
        self.wait_code(1)
        self.display_text_on_screen(text_str='3')
        self.wait_code(1)
        self.display_text_on_screen(text_str='2')
        self.wait_code(1)
        self.display_text_on_screen(text_str='1')
        self.wait_code(1)
        self.display_text_on_screen(text_str='PRESS!')
        self.wait_code(0.5)
        self.trigg_outlet.push_sample(["MVC_press_start"])
        self.wait_code(MVC_window)
        self.trigg_outlet.push_sample(['MVC_press_end'])
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        self.wait_code(0.7)
        self.display_text_on_screen(text_str='RELAX!')
        # Code to change
        self.wait_code(5)
        self.screen.fill(Screen_Col)
        pygame.display.flip()
        self.wait_code(2)

    def stimuli_display(self, stim, Ref_tr=0, red_tr=False, resp_period=False):

        """
        Displays the stimuli on screen.
        :param red_tr:
        :param stim:
        :param Ref_tr:
        :param resp_period:
        :return:
        """
        if Exp_now == "BIS":
            # Display the stimuli for period of time
            pygame.event.clear()
            if resp_period is False:
                # show the stimulus
                if stim == "ons":
                    pygame.draw.circle(self.screen, BLACK,
                                       (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                                       stim_circle_size, width=8)
                    pygame.display.flip()
                    self.trigg_outlet.push_sample(['stim_ons'])
                    if Ref_tr == 0:
                        self.CSV_df_local_BIS.loc[self.total_trial_num, 'stim_ons'] = pylsl.local_clock()
                elif stim == "offs":
                    if Ref_tr == 0 and red_tr is False:
                        # Additional stimulus offset
                        # pygame.draw.circle(self.screen, LIGHT_GREY,
                        #                    (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                        #                    stim_circle_size, width=8)
                        # pygame.display.flip()
                        # self.wait_code(0.05)
                        # No stimulus offset
                        self.screen.fill(Screen_Col)
                        pygame.display.flip()
                        self.CSV_df_local_BIS.loc[self.total_trial_num, 'stim_offs'] = pylsl.local_clock()
                    if Ref_tr == 0:
                        self.trigg_outlet.push_sample(['stim_offs'])
                    self.new_clock = pylsl.local_clock()
                elif stim == "fix":
                    length = 10
                    width = 4
                    pygame.draw.line(self.screen, BLACK,
                                     (self.screen.get_rect().centerx, self.screen.get_rect().centery - length),
                                     (self.screen.get_rect().centerx, self.screen.get_rect().centery + length), width)
                    pygame.draw.line(self.screen, BLACK,
                                     (self.screen.get_rect().centerx - length, self.screen.get_rect().centery),
                                     (self.screen.get_rect().centerx + length, self.screen.get_rect().centery), width)
                    pygame.display.flip()
                    self.wait_code(0.8)
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
        else:
            # show the stimulus
            pygame.draw.circle(self.screen, RED,
                               (self.screen.get_rect().centerx, self.screen.get_rect().centery),
                               stim_circle_size, width=7)
            if stim == "stim_start":
                self.CSV_df_local_LP.loc[self.total_trial_num, 'stim_start'] = pylsl.local_clock()
                self.trigg_outlet.push_sample(['stim_start'])
                pygame.display.flip()
            else:
                self.CSV_df_local_LP.loc[self.total_trial_num, 'stim_end'] = pylsl.local_clock()
                self.trigg_outlet.push_sample(['stim_end'])
                pygame.display.flip()

    def feedback_display(self, T_SOA, Pr):

        """
        This function helps both for
        """

        if T_SOA in interval_array[0:4] and Subj_resp == 'long':
            if Pr == 1:
                if lang[0] == 'E':
                    self.display_text_on_screen(text_str='WRONG',
                                                text_str_2='The interval was SHORTER than the reference')
                elif lang[0] == 'H':
                    self.display_text_on_screen(text_str='WRONG',
                                                text_str_2='המרווח היה קצר יותר מהייחוס.')
                elif lang[0] == 'A':
                    self.display_text_on_screen(text_str='WRONG',
                                                text_str_2='الفاصل الزمني كان أقصر من المرجع.')

                self.redo_trial = True
            else:
                self.CSV_df_local_BIS.loc[self.total_trial_num, 'response_value'] = 0

        elif T_SOA in interval_array[4:8] and Subj_resp == 'short':
            if Pr == 1:
                if lang[0] == 'E':
                    self.display_text_on_screen(text_str='WRONG',
                                                text_str_2='The interval was LONGER than the reference')
                elif lang[0] == 'H':
                    self.display_text_on_screen(text_str='WRONG',
                                                text_str_2='המרווח היה ארוך יותר מהייחוס.')
                elif lang[0] == 'A':
                    self.display_text_on_screen(text_str='WRONG',
                                                text_str_2='الفاصل الزمني كان أطول من المرجع.')

                self.redo_trial = True
            else:
                self.CSV_df_local_BIS.loc[self.total_trial_num, 'response_value'] = 0

        elif T_SOA in interval_array[0:4] and Subj_resp == 'short':
            if Pr == 1:
                self.display_text_on_screen(text_str='CORRECT!!!')
                self.redo_trial = False
            else:
                self.CSV_df_local_BIS.loc[self.total_trial_num, 'response_value'] = 1

        elif T_SOA in interval_array[4:8] and Subj_resp == 'long':
            if Pr == 1:
                self.display_text_on_screen(text_str='CORRECT!!!')
                self.redo_trial = False
            else:
                self.CSV_df_local_BIS.loc[self.total_trial_num, 'response_value'] = 1

        if Pr == 1:
            self.wait_code(1.2)

    def wait_code(self, wait_period, Pr=0, press_period=False, resp_period=False, K_release=False):
        global Subj_resp

        pygame.event.clear()
        timeout_end = pylsl.local_clock() + wait_period
        while pylsl.local_clock() < timeout_end:

            ''' Standard wait (excluded response window) '''
            if resp_period is False:
                if pylsl.local_clock() > timeout_end:
                    break

            ''' This is the actual response!!!
            Divide in 2 keys (A and L) 
            '''
            for event in pygame.event.get():
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_s:
                        K_release = True
                        if resp_period is True:
                            Subj_resp = 'short'
                            if Pr == 0:
                                self.trigg_outlet.push_sample(['key_press'])
                                self.CSV_df_local_BIS.loc[self.total_trial_num, 'response_type'] = Subj_resp
                                self.CSV_df_local_BIS.loc[self.total_trial_num, 'key_press'] = pylsl.local_clock()
                    elif event.key == pygame.K_l:
                        K_release = True
                        if resp_period is True:
                            Subj_resp = 'long'
                            if Pr == 0:
                                self.trigg_outlet.push_sample(['key_press'])
                                self.CSV_df_local_BIS.loc[self.total_trial_num, 'response_type'] = Subj_resp
                                self.CSV_df_local_BIS.loc[self.total_trial_num, 'key_press'] = pylsl.local_clock()

            if K_release is True:
                if press_period is True and resp_period is True:
                    if pylsl.local_clock() - self.new_clock <= wait_period:
                        break

                    elif pylsl.local_clock() - self.new_clock > wait_period:
                        self.screen.fill(Screen_Col)
                        pygame.display.flip()

                        if lang[0] == 'E':
                            self.display_text_on_screen(text_str='TOO SLOW!',
                                                        text_str_2='stay inside the response window')
                        elif lang[0] == 'H':
                            self.display_text_on_screen(text_str='איטי מדי!',
                                                        text_str_2='הישאר בתוך חלון התגובה.')
                        elif lang[0] == 'E':
                            self.display_text_on_screen(text_str='بطيء جدًا!',
                                                        text_str_2='ابق ضمن اطار المدة الزمنية للاستجابة')

                        self.wait_code(0.7)
                        self.redo_trial = True
                        break

                elif press_period is True and resp_period is False:
                    self.screen.fill(Screen_Col)
                    pygame.display.flip()
                    if lang[0] == 'E':
                        self.display_text_on_screen(text_str='DO NOT PRESS THE KEY IN ADVANCE!')
                    elif lang[0] == 'H':
                        self.display_text_on_screen(text_str='אל תלחץ על המקש מראש!')
                    elif lang[0] == 'A':
                        self.display_text_on_screen(text_str='لا تضغط على المفتاح مسبقًا!')

                    self.wait_code(0.7)
                    self.redo_trial = True
                    break

    def run_trial(self, T_SOA, PreStim_gap=0, ITI_gap=0, Trial_nr=0, Pr=0, Ref_tr=0,
                  Curr_block=0, Curr_trial=0):

        '''
         ####### BisectEmg - experiment #######
        '''

        self.does_he_want_out()  # checks if ESCAPE was pressed

        if Exp_now == "BIS":

            redo_trial = False

            if Pr == 1 or Ref_tr == 1:
                Trial_nr = 0
            else:
                Trial_nr = Trial_nr + 1

            if Ref_tr == 0:
                # Define the cumulative trials
                if Pr == 1:
                    self.CSV_df_local_BIS.loc[self.total_trial_num, 'Trial'] = 0
                else:
                    self.total_trial_num = self.total_trial_num + 1
                    self.CSV_df_local_BIS.loc[self.total_trial_num, 'Trial'] = self.total_trial_num
                if Pr == 1:
                    self.CSV_df_local_BIS.loc[self.total_trial_num, 'Practice'] = str(1)
                else:
                    self.CSV_df_local_BIS.loc[self.total_trial_num, 'Practice'] = str(0)

                self.CSV_df_local_BIS.loc[self.total_trial_num, 'Foreperiod'] = str(T_SOA)
                self.CSV_df_local_BIS.loc[self.total_trial_num, 'Block'] = str(Curr_block)

                # ------- TRIAL STARTS --------- #
                self.CSV_df_local_BIS.loc[self.total_trial_num, 'trial_start'] = pylsl.local_clock()
                self.trigg_outlet.push_sample(['trial_start'])

            # Show the screen before the fixation cross
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            if Trial_nr == 1:
                self.wait_code(0.6)
            else:
                self.wait_code(0.4)

            if Ref_tr == 0:
                # Fixation cross
                self.stimuli_display("fix", Ref_tr, redo_trial)
                self.trigg_outlet.push_sample(['stim_fix'])
                self.CSV_df_local_BIS.loc[self.total_trial_num, 'stim_fix'] = pylsl.local_clock()
                # self-initiated trial (both keys press)
                self.wait_for_press()

            if Ref_tr == 0:
                self.wait_code(PreStim_gap, Pr, press_period=True)
            else:
                self.wait_code(PreStim_gap)

            if not self.redo_trial:
                self.stimuli_display("ons", Ref_tr, redo_trial)
                self.wait_code(T_SOA, Pr, press_period=True)
                if self.redo_trial is False:
                    self.stimuli_display("offs", Ref_tr, redo_trial)
                    # response window
                    self.display_text_on_screen(text_str='')
                    if Ref_tr == 0:
                        self.wait_code(response_window, Pr, press_period=True, resp_period=True)
                        # press/release finger
                        if Pr == 0:
                            if self.redo_trial is False:
                                self.stimuli_display("resp", Ref_tr, redo_trial, resp_period=True)
                                self.wait_code(0.05, Pr)
                                self.feedback_display(T_SOA, Pr)
                        else:
                            self.feedback_display(T_SOA, Pr)

                self.display_text_on_screen(text_str='')
                self.wait_code(0.8)

            if self.redo_trial:
                self.redo_trial = False
                if Ref_tr == 0:
                    self.trigg_outlet.push_sample(['trial_end'])
                    self.CSV_df_local_BIS.loc[self.total_trial_num, 'trial_end'] = pylsl.local_clock()
                self.CSV_df_local_BIS.loc[self.total_trial_num, 'bad_trial'] = 1
                self.run_trial(T_SOA, PreStim_gap, ITI_gap, Trial_nr, Pr, Ref_tr, Curr_block, Curr_trial)
            else:
                if Ref_tr == 0:
                    self.trigg_outlet.push_sample(['trial_end'])
                    self.CSV_df_local_BIS.loc[self.total_trial_num, 'trial_end'] = pylsl.local_clock()
                    self.CSV_df_local_BIS.loc[self.total_trial_num, 'bad_trial'] = 0

        else:
            '''
             ####### LaPress - experiment #######
            '''

            self.does_he_want_out()  # checks if ESCAPE was pressed
            self.CSV_df_local_LP.loc[self.total_trial_num, 'Foreperiod'] = str(T_SOA)

            # ------- TRIAL STARTS --------- #
            self.CSV_df_local_LP.loc[self.total_trial_num, 'LP_trial_start'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['LP_trial_start'])
            self.wait_code(0.2)
            self.display_text_on_screen(text_str='Start')
            self.wait_code(1.5)
            # permanent display
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            self.wait_code(3)
            # Show the start stimulus
            self.stimuli_display("stim_start")
            self.wait_code(1.2) # length of the red stimulus 1
            # permanent display
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            # Experimental duration
            self.wait_code(T_SOA)
            # Show the end stimulus
            self.stimuli_display("stim_end")
            self.wait_code(1.2) # length of the red stimulus 2
            # permanent display
            self.screen.fill(Screen_Col)
            pygame.display.flip()
            self.wait_code(1)
            self.time_estimate_display()
            self.wait_code(1)
            self.CSV_df_local_LP.loc[self.total_trial_num, 'LP_trial_end'] = pylsl.local_clock()
            self.trigg_outlet.push_sample(['LP_trial_end'])
            self.wait_code(0.2)


if __name__ == '__main__':

    ''' CREATION TRIGGER STREAM'''

    trigg_info = pylsl.StreamInfo('My_Markers', 'Markers', 1, 0, 'string', '1367D1')
    trigg_outlet = pylsl.StreamOutlet(trigg_info)

    if not Only_visual:
        app = App(LabRecorder_path, Keyboard_path)
        app.root.mainloop()

    # print(name)
    # print(number)
    # print(lang[0])

    ''' EXPERIMENTs START '''

    Experiment = BisectionTask()
    Experiment.trigg_outlet = trigg_outlet
    pygame.mouse.set_visible(False)

    '''
    ###############################
     ##### LaPress  #######
    ###############################
    '''
    Experiment.opening_exp_1(lang)

    if Exp_LP_mood is True:
        Exp_now = "LP"
        if Instructions is True:
            Experiment.exp_instructions_1()
        trigg_outlet.push_sample(['Exp_start_LP'])
        Experiment.run_trial(trial_SOA_LP)
        # Save CSV
        if Save_files is True:
            Experiment.CSV_df_local_LP.to_csv(csv_output_local_LP + str(name[0]) + '_' + str(number[0]) + '.csv',
                                              index=False)

        trigg_outlet.push_sample(['Exp_end_LP'])
        Experiment.end_instructions_1()

    # To be sure that the data are saved
    time.sleep(1)

    '''
    ###############################
     ##### MVC task #######
    ###############################
    '''
    if MVC_mood is True:
        trigg_outlet.push_sample(['MVC_start'])
        if Instructions is True:
            trigg_outlet.push_sample(['MVC_instr_start'])
            Experiment.MVC_instructions()
            trigg_outlet.push_sample(['MVC_instr_end'])
            for i in range(nr_MVC):
                Experiment.mvc_trial(i)
        trigg_outlet.push_sample(['MVC_end'])

    '''
    ###############################
     ##### BISECT EMG #######
    ###############################
    '''

    pool_creation()
    Exp_now = "BIS"

    '''
     ##### PRACTICE #######
    '''

    if Ref_BIS_mood is True:
        Practice = 1
        Ref_trials = 1
        trigg_outlet.push_sample(['Pr_start'])
        Experiment.practice_inst(practice_part=1)
        Nr_curr_trial = 0
        for Active_trial in range(len(intervals_pool_REF[0])):
            # Nr_curr_trial = Nr_curr_trial + 1
            trial_SOA = intervals_pool_REF[0][Active_trial]
            Trial_PreStim = Pre_stim_ITI_REF[0][Active_trial]
            Trial_gap = Gap_ITI_REF[0][Active_trial]
            Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_gap, Active_trial, Practice, Ref_trials, 0,
                                 Nr_curr_trial)

    if Prac_BIS_mood is True:
        Experiment.practice_inst(practice_part=2)
        Practice = 1
        Ref_trials = 0
        Nr_curr_trial = 0
        for Active_trial in range(len(intervals_pool_PR[0])):
            # Nr_curr_trial = Nr_curr_trial + 1
            trial_SOA = intervals_pool_PR[0][Active_trial]
            Trial_PreStim = Pre_stim_ITI_PR[0][Active_trial]
            Trial_gap = Gap_ITI_PR[0][Active_trial]
            Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_gap, Active_trial, Practice, Ref_trials, 0,
                                 Nr_curr_trial)
            if Save_files is True:
                Experiment.CSV_df_local_BIS.to_csv(csv_output_local_BIS + str(name[0]) + '_' + str(number[0]) + '.csv',
                                                   index=False)
        trigg_outlet.push_sample(['Pr_end'])

    '''
     ##### MAIN EXPERIMENT #######
    '''
    if Exp_BIS_mood is True:
        Practice = 0
        # Ref_trials = 0
        if Instructions is True:
            Experiment.exp_instructions_2()
        trigg_outlet.push_sample(['Exp_start_BIS'])
        Nr_curr_block = 0
        Nr_curr_trial = 0

        ''' RUNNING: BLOCK'''
        for Active_Block in range(len(intervals_pool)):

            ''' Shows 3 references'''
            Ref_trials = 1
            if lang[0] == 'E':
                Experiment.display_text_on_screen(
                    text_str='Before the new block, you will see again the new references',
                    text_str_5='To continue, press SPACE')
            elif lang[0] == 'H':
                Experiment.display_text_on_screen(
                    text_str='לפני הבלוק החדש, תראה שוב את נקודות הייחוס החדשות.',
                    text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            elif lang[0] == 'A':
                Experiment.display_text_on_screen(
                    text_str='قبل المجموعة الجديدة، سترى مرة أخرى المراجع الجديدة.',
                    text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')
            Experiment.wait_for_press()
            Experiment.wait_code(0.001)

            for Active_trial in range(len(intervals_pool_REF[0])):
                # Nr_curr_trial = Nr_curr_trial + 1
                trial_SOA = intervals_pool_REF[0][Active_trial]
                Trial_PreStim = Pre_stim_ITI_REF[0][Active_trial]
                Trial_gap = Gap_ITI_REF[0][Active_trial]
                Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_gap, Active_trial, Practice, Ref_trials, 0,
                                     Nr_curr_trial)

            if lang[0] == 'E':
                Experiment.display_text_on_screen(text_str='Ready to start the new block',
                                                  text_str_5='To continue, press SPACE')
            elif lang[0] == 'H':
                Experiment.display_text_on_screen(text_str='מוכן להתחיל את הבלוק החדש?',
                                                  text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
            elif lang[0] == 'A':
                Experiment.display_text_on_screen(text_str='جاهز لبدء المجموعة الجديدة؟ ',
                                                  text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')

            Experiment.wait_for_press()

            ''' Start the new block'''
            trigg_outlet.push_sample(['Block_start'])
            Experiment.wait_code(0.01)
            Ref_trials = 0
            # Nr_curr_trial = 0
            for Active_trial in range(len(intervals_pool[0])):
                trial_SOA = intervals_pool[Active_Block][Active_trial]
                Trial_PreStim = Pre_stim_ITI[Active_Block][Active_trial]
                Trial_gap = Gap_ITI[Active_Block][Active_trial]
                Nr_curr_trial = Nr_curr_trial + 1
                Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_gap, Active_trial, Practice, Ref_trials,
                                     Nr_curr_block + 1,
                                     Nr_curr_trial)
                # Save CSV
                if Save_files is True:
                    Experiment.CSV_df_local_BIS.to_csv(csv_output_local_BIS + str(name[0]) + '_' + str(number[0]) + '.csv',
                                                       index=False)

            if Active_Block == len(intervals_pool) - 1:
                trigg_outlet.push_sample(['Block_end'])
                Experiment.wait_code(0.005)
                trigg_outlet.push_sample(['Exp_end_BIS'])

                if lang[0] == 'E':
                    Experiment.display_text_on_screen(text_str='Good! You finished the experiment',
                                                      text_str_5='to continue, Press SPACE')
                elif lang[0] == 'H':
                    Experiment.display_text_on_screen(text_str='מעולה! סיימת את הניסוי',
                                                      text_str_2='להמשך, לחץ על מקש הרווח SPACE.')
                elif lang[0] == 'A':
                    Experiment.display_text_on_screen(text_str='رائع! انهيت التجربة',
                                                      text_str_2='للمتابعة، اضغط على مفتاح المسافة SPACE')
                Experiment.wait_for_press()
            else:
                trigg_outlet.push_sample(['Block_end'])
                Experiment.wait_code(0.005)
                trigg_outlet.push_sample(['Break_start'])
                Nr_curr_block = Nr_curr_block + 1

                if lang[0] == 'E':
                    Experiment.display_text_on_screen(text_str='Good! Take a break',
                                                      text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                                      text_str_4='Wait...')
                elif lang[0] == 'H':
                    Experiment.display_text_on_screen(text_str='מעולה! קח הפסקה',
                                                      text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                                      text_str_4='חכה...')
                elif lang[0] == 'A':
                    Experiment.display_text_on_screen(text_str='جيد! خذ استراحة',
                                                      text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                                      text_str_4='انتظر...')

                #  mandatory pause during the break (increase during the experiment)
                Experiment.wait_code(Wait_blocks)
                if lang[0] == 'E':
                    Experiment.display_text_on_screen(
                        text_str='If you fell that you need to relax more, take your time.',
                        text_str_2='Lay down your index fingers on the buttons RED and GREEN',
                        text_str_5='To continue, Press SPACE key')
                if lang[0] == 'H':
                    Experiment.display_text_on_screen(
                        text_str='אם אתה מרגיש שאתה צריך להירגע יותר, קח את הזמן שלך.',
                        text_str_2='הנח את אצבעותיך על הכפתורים האדום והירוק.',
                        text_str_5='להמשך, לחץ על מקש הרווח SPACE.')
                if lang[0] == 'A':
                    Experiment.display_text_on_screen(
                        text_str='إذا شعرت أنك بحاجة إلى المزيد من الاسترخاء، خذ وقتك.',
                        text_str_2='ضع كل من سبابتيك على الزرين الأحمر والأخضر.',
                        text_str_5='للمتابعة، اضغط على مفتاح المسافة SPACE')

                Experiment.wait_for_press()

                ###########################
                # Additional practice in the middle of the experiment
                print(Nr_curr_block)
                print(nr_blocks)
                if Nr_curr_block == nr_blocks/2:
                    Experiment.practice_inst(practice_part=3)
                    Practice = 1
                    Ref_trials = 0
                    Nr_curr_trial = 0
                    for Active_trial in range(len(intervals_pool_PR[0])):
                        trial_SOA = intervals_pool_PR[0][Active_trial]
                        Trial_PreStim = Pre_stim_ITI_PR[0][Active_trial]
                        Trial_gap = Gap_ITI_PR[0][Active_trial]
                        Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_gap, Active_trial, Practice, Ref_trials, 0,
                                             Nr_curr_trial)
                        if Save_files is True:
                            Experiment.CSV_df_local_BIS.to_csv(
                                csv_output_local_BIS + str(name[0]) + '_' + str(number[0]) + '.csv',
                                index=False)
                        # trigg_outlet.push_sample(['Pr_end'])
                    Practice = 0

                trigg_outlet.push_sample(['Break_end'])
                Experiment.wait_code(0.001)

        if lang[0] == 'E':
              Experiment.display_text_on_screen(text_str='Thanks for the participation :)',
                                                 text_str_2='Call the experimenter')
        elif lang[0] == 'H':
              Experiment.display_text_on_screen(text_str='תודה על ההשתתפות',
                                                  text_str_2='תקרא לנסיין')
        elif lang[0] == 'A':
              Experiment.display_text_on_screen(text_str='شكرا على المشاركة',
                                              text_str_2='يمكنك ان تنادي المجرب')
        Experiment.wait_for_press()

    # To be sure that the data are saved
    time.sleep(3)
    # End of the experiment
    pygame.display.quit()
    pygame.quit()
    # # close the stream
    if not Only_visual:
        if not EEG_laptop:
            # close the process
            Ni_collect_process.terminate()
        if app.LabRecorder_var != 0:
            # s.sendall(b"stop\n")
            os.system("taskkill /f /im LabRecorder.exe")
        # if app.Keyboard_var != 0:
        #     os.system("taskkill /f /im Keyboard.exe")
    #
    exit()
    # quit()
