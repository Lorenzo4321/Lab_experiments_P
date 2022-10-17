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
        self.font = pygame.font.SysFont("Arial", 30)
        self.text_color = text_color
        self.size = size
        self.Full_screen = Full_screen
        if Full_screen is False:
            self.py_screen = pygame.display.set_mode(size, vsync=1)
        else:
            self.py_screen = pygame.display.set_mode(size, pygame.FULLSCREEN)
        self.screen_centery = self.py_screen.get_rect().centery
        self.screen_centerx = self.py_screen.get_rect().centerx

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


    def display_text_on_screen(self, text_str='', text_str_2='', text_str_3='', text_str_4='', text_str_5=''):
        self.py_screen.fill(Screen_Col)
        pygame.display.flip()

        text = self.font.render(text_str, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.py_screen.get_rect().centerx
        textrect.centery = self.py_screen.get_rect().centery - 50
        self.py_screen.blit(text, textrect)

        text = self.font.render(text_str_2, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.py_screen.get_rect().centerx
        textrect.centery = self.py_screen.get_rect().centery
        self.py_screen.blit(text, textrect)

        text = self.font.render(text_str_3, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.py_screen.get_rect().centerx
        textrect.centery = self.py_screen.get_rect().centery + 50
        self.py_screen.blit(text, textrect)

        text = self.font.render(text_str_4, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.py_screen.get_rect().centerx
        textrect.centery = self.py_screen.get_rect().centery + 100
        self.py_screen.blit(text, textrect)

        text = self.font.render(text_str_5, True, self.text_color)
        textrect = text.get_rect()
        textrect.centerx = self.py_screen.get_rect().centerx
        textrect.centery = self.py_screen.get_rect().centery + 150
        self.py_screen.blit(text, textrect)

        pygame.display.flip()
