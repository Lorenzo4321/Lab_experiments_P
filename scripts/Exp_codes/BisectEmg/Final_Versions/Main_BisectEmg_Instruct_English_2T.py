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

Experiment.display_text_on_screen(text_str='Good! Take a break',
                                  text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                  text_str_4='Wait...')

Experiment.display_text_on_screen(text_str='Ready to start the new block?',
                                  text_str_5='To continue, press SPACE')

Experiment.display_text_on_screen(
    text_str='If you feel that you need to relax more, take your time.',
    text_str_2='Lay down your index fingers on the buttons RED and GREEN',
    text_str_5='To continue, Press SPACE key')

if practice_part == 3:
    self.display_text_on_screen(
        text_str='Nice, you are in the middle of the experiment!',
        text_str_2='Now we will repeat a short practice, before proceeding with the next half of the experiment.',
        text_str_3='This means that now you will see again the feedbacks of your responses',
        text_str_5='To continue, press SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='After your response, you will see a word on the screen, representing your feedback',
        text_str_2='In case of a mistake, you will see the word "WRONG", followed by actual the right answer',
        text_str_3='Otherwise, you will see the word CORRECT.',
        text_str_5='To continue, press SPACE')
    self.wait_for_press()
    self.display_text_on_screen(text_str='Ready?',
                                text_str_5='To continue, press SPACE')
    self.wait_for_press()


Experiment.display_text_on_screen(
    text_str='Good! Now you can continue with the main experiment.',
    text_str_5='To continue, Press SPACE key')
