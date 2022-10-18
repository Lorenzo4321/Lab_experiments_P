import pygame
import os
import socket as s
import Parameters_FINAL as Par

Full_screen = False
size = 1400, 700
Screen_Col = Par.LIGHT_GREY
text_color = Par.WHITE


class TaskFunctions:
    def __init__(self):
        pygame.init()
        self.CSV_main_exp = ''
        self.font = pygame.font.SysFont("Arial", 30)
        self.text_color = text_color
        self.size = size
        self.Full_screen = Full_screen
        if Full_screen is False:
            self.screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.screen = pygame.display.set_mode(size, pygame.FULLSCREEN)
        self.screen_cnty = self.screen.get_rect().centery
        self.screen_cntx = self.screen.get_rect().centerx
        self.total_trial_num = 0

    def does_he_want_out(self):
        """
        Checks last pygame events to see if ESCAPE button was presses.
        if so, moves to the exit screen.
        """
        pygame.event.clear()
        for event in pygame.event.get():
            if event.key == pygame.K_ESCAPE:
                self.save_CSV()
                self.quit_exp()

    # def save_CSV(self):
    #     # create CSV
    #     CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',index=False)
    #     force_acquisition.CSV_df_triggers.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',index=False)

    def quit_exp(self):
        # End of the experiment
        pygame.display.quit()
        pygame.quit()
        # close the stream
        # if not Only_visual and not Display2_pc:
        #     if not Only_visual:
        #         if not Display2_pc:
        #             # close the process
        #             Ni_collect_process.terminate()
        #         if app.LabRecorder_var != 0:
        #             s.sendall(b"stop\n")
        #             os.system("taskkill /f /im LabRecorder.exe")
        #         if app.Keyboard_var != 0:
        #             os.system("taskkill /f /im Keyboard.exe")
        # exit()
        # quit()

    def wait_for_press(self):
        """
        Wait until a key is pressed
        """
        pygame.event.clear()
        continue_flag = True
        while continue_flag:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.cur_key = "SPACE"
                        continue_flag = False
                        pygame.event.clear()
                        # return cur_key
                        break
                    if event.key == pygame.K_d:
                        continue_flag = False
                        pygame.event.clear()
                        # return cur_key
                        break
                    if event.key == pygame.K_a:
                        continue_flag = False
                        pygame.event.clear()
                        # return cur_key
                        break
                    if event.key == pygame.K_ESCAPE:
                        self.des_he_want_out()




class Instructions:

    def __init__(self):
        pygame.init()
        self.CSV_main_exp = ''
        self.font = pygame.font.SysFont("Arial", 30)
        self.text_color = text_color
        self.size = size
        self.Full_screen = Full_screen
        if Full_screen is False:
            self.screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.screen = pygame.display.set_mode(size, pygame.FULLSCREEN)
        self.screen_cnty = self.screen.get_rect().centery
        self.screen_cntx = self.screen.get_rect().centerx
        self.total_trial_num = 0

    def wait_for_press(self):
        """
        Wait until a key is pressed
        """
        pygame.event.clear()
        continue_flag = True
        while continue_flag:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.cur_key = "SPACE"
                        continue_flag = False
                        pygame.event.clear()
                        # return cur_key
                        break
                    if event.key == pygame.K_d:
                        continue_flag = False
                        pygame.event.clear()
                        # return cur_key
                        break
                    if event.key == pygame.K_a:
                        continue_flag = False
                        pygame.event.clear()
                        # return cur_key
                        break
                    if event.key == pygame.K_ESCAPE:
                        self.des_he_want_out()

    def display_text_on_screen(self, text_str='', text_str_2='', text_str_3='', text_str_4='', text_str_5=''):
        self.screen.fill(Screen_Col)
        pygame.display.flip()

        text = self.font.render(text_str, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen_cntx
        textrect.centery = self.screen_cnty - 50
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_2, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen_cntx
        textrect.centery = self.screen_cnty
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_3, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen_cntx
        textrect.centery = self.screen_cnty + 50
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_4, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen_cntx
        textrect.centery = self.screen_cnty + 100
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_5, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.screen_cntx
        textrect.centery = self.screen_cnty + 150
        self.screen.blit(text, textrect)

        pygame.display.flip()

    def exp1_intro(self):
        self.disp_txt(text_str='Hello and welcome to our experiment!!!',
                      text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.disp_txt(
            text_str='To complete the experiment you will have to use different force levels.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.disp_txt(
            text_str='We will start with a small practice.',
            text_str_2='This will help you to understand how to use the force correctly throughout the experiment.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()

    def force_instruction_practice(self):
        self.disp_txt(
            text_str='In this part, before the start of each trial you will see a screen with the word FORCE.',
            text_str_2='This screen will be followed by another screen with the word PRESS.',
            text_str_3='After these screens, a static black empty circle will appear in the center of the screen.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.disp_txt(
            text_str='At this point you will must start to press the force transducer with you index finger.',
            text_str_2='Press gradually the sensor (do not put an exaggerated amount of force).',
            text_str_3='While you are pressing, you will see a colour gradient inside the empty circle changing '
                       'accordingly.',
            text_str_5='To continue, press SPACE')
        self.wait_for_press()
        self.disp_txt(
            text_str='At a certain moment you will see a small red dot appearing inside the empty circle.',
            text_str_2='This means that you have reached the RIGHT AMOUNT OF FORCE.',
            text_str_3='IMPORTANT: from this moment, what you have to do is to MAINTAIN THE FORCE AS STABLE AS '
                       'POSSIBLE.',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='While maintaining the force, you will see two black dots appearing in sequence inside the empty circle.',
            text_str_2='these two black dots are separated by a specific interval of time.',
            text_str_3='IMPORTANT: This is the interval of time that you have to memorize.',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='After the second black dot has disappeared, a third dot of a different colour (a light grey), will appear.',
            text_str_2='At this point what you have to do is to REPRODUCE THE PREVIOUS INTERVAL (between the black dots).',
            text_str_3='HOW TO DO THAT: when you think that the same amount of time is passed, release the finger from the sensor.',
            text_str_4='The removal of the finger will be indicated by the appearance of a black dot.',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='IMPORTANT: the maintenance of a constant force is required!!!',
            text_str_2='Big variations in force before the right time of response (at the end of reproduction period) will determine a wrong trial.',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='In case your force will be too high, you will see the half-superior part of the circle become red.',
            text_str_2='In case your force will be too low, you will see the half-inferior part of the circle become red.',
            text_str_3='In both the cases, the trial will be wrong and you will have to repeat it.',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='If the instruction are clear, you can start with the first part of the practice.',
            text_str_5='To continue, press SPACE')
        self.wait()

    def no_force_instruction_practice(self):
        self.disp_txt(
            text_str='AMAZING!',
            text_str_2='Now we will pass to the second part of the practice.',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='In this case you will see a screen with the word no force "NO FORCE".',
            text_str_2='Conversely from the first part, in this case you must not press the sensor from the start of the trial (rest your finger).',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='The trials will be the same of the ones you met in the previous part.',
            text_str_2='There will be the same two 2 black dots separated by an amount of time that you have to memorize.',
            text_str_3='After these, a gap time and the light grey dots (that tells you the start of the reproduction period) will appear.',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='WHAT IS DIFFERENT?',
            text_str_2='in this case, when you think that the reproduction period is finished, you will have to press the the force transducer.',
            text_str_3='IMPORTANT: the force transducer is sensible enough, you do not need a big pressure!',
            text_str_4='Press it like you would press a key in the keyboard.',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='As before, your response (end of the reproduction) will be marked by a black dot.',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='If the instruction are clear, you can start with the second part of the practice.',
            text_str_5='To continue, press SPACE')
        self.wait()

    def real_exp_instructions(self):
        self.disp_txt(
            text_str='WONDERFUL!',
            text_str_2='Now you are ready for the real experiment!',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='In the real experiment you will play with both the force conditions',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='throughout the experiment you will have breaks after a certain amount of trials',
            text_str_2='During this period you can relax a bit',
            text_str_3='You can restart automatically a new trial pressing SPACE',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='You can call the experimenter in every moment during the experiment',
            text_str_5='To continue, press SPACE')
        self.wait()

    def ready_screen(self):
        self.disp_txt(text_str='Ready?',
                      text_str_5='To continue, press SPACE')
        self.wait()

    def question_screen(self):
        self.disp_txt(text_str='Was the second interval longer or shorter?',
                      text_str_2='A = shorter                D = longer',
                      text_str_5='To continue, press SPACE')
        self.wait()

    def pract_end(self):
        self.disp_txt(text_str='Good! You finished the practice',
                      text_str_2='to continue, Press SPACE key')
        self.wait()

    def exp_end(self):
        self.disp_txt(text_str='Good! You finished the experiment',
                      text_str_5='to continue, Press SPACE key')
        self.wait()

    def thanks(self):
        self.disp_txt(text_str='Thanks for the participation',
                      text_str_2='To finish, Press SPACE key')
        self.wait()

    def end_block(self, Nr_curr_block, nr_blocks):
        self.display_text_on_screen(text_str='Good! Take a break',
                                    text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                    text_str_5='to continue, Press SPACE key')
        self.wait_for_press()

    def mvc_instructions(self):
        self.disp_txt(
            text_str='In this part, I will calculate your maximum voluntary contraction (MVC).',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='You will a screen with the word "READY?" followed by a second screen with the word "PRESS".',
            text_str_2='When you will see the word "PRESS", what you have to do is to press AS MUCH AS YOU CAN the force transducer',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='After pressing, you will have 7 second of a relaxation, and a new trial will start.',
            text_str_2='You will perform 3 trials in total ',
            text_str_5='To continue, press SPACE')
        self.wait()
        self.disp_txt(
            text_str='Remember, press for all the period in which the word PRESS will appear on the screen',
            text_str_5='To start the test, press SPACE')
        self.wait()
