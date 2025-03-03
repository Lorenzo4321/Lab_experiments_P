
""" INSTRUCTIONS """

def opening_exp(self):
    self.display_text_on_screen(text_str='Hello and welcome to our experiment!!!',
                                text_str_3='Wait for the experimenter!')
    self.wait_for_press()

def MVC_instructions(self):
    self.display_text_on_screen(text_str='In this part, I will calculate your maximum voluntary contraction (MVC).',
                                text_str_5='To continue, press SPACE')
    self.wait_for_press()
    self.display_text_on_screen(text_str='You will a screen with the word "READY?" followed by a word "PRESS!".',
                                text_str_2='When you see the word "PRESS!", you must grip AS HARD AS you can the small plastic cube.',
                                text_str_3='Grip until you see the word "PRESS!" disappearing from the screen.',
                                text_str_5='To continue, press SPACE')
    self.wait_for_press()
    self.display_text_on_screen(
        text_str='After that, you will have 7 second of a relaxation and a new trial will start.',
        text_str_2='You will perform 3 trials in total.',
        text_str_5='To continue, press SPACE')
    self.wait_for_press()
    self.display_text_on_screen(text_str='Remember, press for all the period the word will appear on the screen.',
                                text_str_5='To start the test, press SPACE')
    self.wait_for_press()

def practice_inst(self, practice_part):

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
            text_str='Lay down your index fingers on the buttons "A" and "K".',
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
            text_str='Release the button "A" if the circle on the screen was SHORTER than the references circles.',
            text_str_2='Release the button "K" if the circle on the screen was LONGER than the references circles.',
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

    '''
    ########################
    Experiment instructions
    ########################
    '''

def exp_instructions(self):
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

