def exp_instructions_1(self):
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


def time_estimate_display(self):

    self.display_text_on_screen(text_str='How long was the time period between the two red circles?',
                                text_str_5='Wait for the experimenter!')
    self.wait_for_press()


def end_instructions_1(self):
    self.display_text_on_screen(
        text_str='Good! You finished the first experiment',
        text_str_5='To continue, press SPACE')
    self.wait_for_press()

def opening_exp_2(self):

    # if lang[0] == 'E':
    self.display_text_on_screen(text_str='Now we will start with the second experiment.',
                                text_str_5='To continue, press SPACE')
    self.wait_for_press()

# SCREENS OUTSIDE THE INSTRUCTIONS

self.display_text_on_screen(text_str='WRONG',
                            text_str_2='The interval was SHORTER than the reference')

self.display_text_on_screen(text_str='WRONG',
                            text_str_2='The interval was LONGER than the reference')

self.display_text_on_screen(text_str='CORRECT!!!')


self.display_text_on_screen(text_str='TOO SLOW!',
                            text_str_2='stay inside the response window')

self.display_text_on_screen(text_str='DO NOT PRESS THE KEY IN ADVANCE!')

Experiment.display_text_on_screen(
    text_str='Before the new block, you will see again the new references',
    text_str_5='To continue, press SPACE')

Experiment.display_text_on_screen(text_str='Ready to start the new block',
                                  text_str_5='To continue, press SPACE')

Experiment.display_text_on_screen(
    text_str='If you fell that you need to relax more, take your time.',
    text_str_2='Lay down your left hand with the index finger on the buttons "D" and "K"',
    text_str_5='To continue, Press SPACE key')
