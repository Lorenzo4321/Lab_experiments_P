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
