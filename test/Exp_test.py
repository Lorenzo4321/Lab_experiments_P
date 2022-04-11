# External packages
from os import getcwd
import sys
import pygame

# Add the path in which codes and modules are
sys.path.append(getcwd() + '\\test\\')

# Experiment classes
from ForceExperimentsClass import StimuliTask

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

# Screen
Full_screen = False
WIDTH = 1400
HEIGHT = 700
screen_size = WIDTH, HEIGHT

# colours, sizes and shapes
Screen_col = DARK_DARK_GREY
fixation_color = RED
fixation_size = 4
stimulus_col = BLACK
stimulus_size = 4

# wait time
stimulus_length = 1
fixation_length = 1  # amount of time the fixation point is displayed
Pre_fixation_time = 1
After_fixation_time = 1  # period of time between the fixation point and the first circle
inter_trial_delay = 0.5  # delay between end of trial and fixation of the next trial.
response_time = 4
after_response_time = 0.02
SOA = 1


if __name__ == "__main__" :

    Exp = StimuliTask(Full_screen,
                      screen_size,
                      Screen_col,
                      fixation_color,
                      fixation_size,
                      stimulus_col,
                      stimulus_size)

    Exp.fixation_display(stimulus_length, SOA)

    pygame.quit()
    exit()



