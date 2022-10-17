# External packages
import time
import os
import pygame
import tkinter as tk
from tkinter import messagebox
import multiprocessing
from sys import exit
import socket
import pylsl
import numpy as np

# Choose the computer
Display2_pc = False  # if false, you are in your personal laptop

# Paths programs needed
if Display2_pc is True:
    LabRecorder_path = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\scripts\Exp_codes" \
                       r"\LabRec\LabRecorder_Disp2_HBFS.lnk "
    Keyboard_path = r"c:\Users\owner\labstreaminglayer\Apps\Keyboard\Keyboard.exe"
    csv_output_local = r"c:\Users\owner\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2" \
                       r"\HBFS\CSV\\ "
else:
    LabRecorder_path = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\scripts\Exp_codes\LabRec" \
                       r"\LabRecorder_Tests.lnk "
    csv_output_local = r"c:\Users\loren\Documents\PYTHON\Force_experiments_P\data\Local\HBFS\CSV\\"

# Visualize only visual task
Only_visual = True

if Only_visual is True:
    # Force recording
    Ni_card = False
else:
    # import the GUI
    from GUI3_FINAL import App, name, number
    # Force recording
    from force_acquisition import ni_data_collection

# Choose the modality
Instructions = False  # False = skip the instructions
Practice_f = False  # False = Skip the practice
Practice_nf = False  # False = Skip the practice
Experiment_mood = True  # False = Skip the experiment
MVC_param = True   # To MVC or not to MVC, that is the question: False = skip MVC

# MVC
nr_MVC = 3
MVC_window = 5
MVC_threshold = 0.5  # what is the limited force to be considered a press

from Pool_creation import force_pool, force_pool_PR, foreperiods_pool_PR, Pre_stim_ITI, foreperiods_pool, Pre_stim_ITI_PR


if __name__ == '__main__':

    # =================
    # === LSL ===
    # =================

    # import the trigger stream
    trigg_info = pylsl.stream_info('My_Markers', 'Markers', 1, 0, 'string', '1367D1')
    trigg_outlet = pylsl.stream_outlet(trigg_info)

    ''' RECORDING PROCEDURE'''
    mgr = multiprocessing.Manager()
    between_process_force_list = mgr.list()


    if not Only_visual:
        if Display2_pc is True:
            app = App(LabRecorder_path, Keyboard_path, Ni_collect_process)
        else:
            app = App(LabRecorder_path, "", Ni_collect_process)

        app.root.mainloop()

        if app.Quit_var == 0:

            if app.Ni_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='No Ni Card Signal. \nWould you like to proceed?', )
                if result is False:
                    quit()

            # message if LabRecorder not activated
            if app.LabRecorder_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='LabRecorder not active. \n Do you wish to proceed?', )
                if result is False:
                    quit()
            else:
                s = socket.create_connection(("", 22345))

            # message if Keyboard is not activated
            if app.Keyboard_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='Keyboard.exe is not active. \n Do you wish to proceed?', )
                if result is False:
                    quit()

        else:
            quit()

    ''' 
    @@@@@@@@@@@@@@@@@@@@@@@@
    EXPERIMENT START
    @@@@@@@@@@@@@@@@@@@@@@@@
    '''
    import Instructions_FINAL
    import Parameters_FINAL
    import force_acquisition
    Par = Parameters_FINAL.Parameters(Full_screen, size)
    Instr = Instructions_FINAL.Exp_instr(Screen_Col=Screen_Col, text_color=text_color, screen=Par.py_screen)
    Experiment = mvc_task()
    # Experiment.trigg_outlet = trigg_outlet
    # pygame.mouse.set_visible(False)

    ###############################
    ##### MVC TASK #####
    if MVC_param is True:
        force_acquisition.trigg_collection(['MVC_start'])
        # trigg_outlet.push_sample(['MVC_start'])
        MVC_trial_num = 1
        force_acquisition.trigg_collection(['MVC_instr_start'])
        # trigg_outlet.push_sample(['MVC_instr_start'])
        Instr.mvc_instructions()
        trigg_outlet.push_sample(['MVC_instr_end'])
        for i in range(nr_MVC):
            Experiment.MVC_trial(MVC_trial_num)
            Experiment.MVC_CSV['MVC' + str(i+1)] = Experiment.subj_MVC[i]
            MVC_trial_num += 1
        Experiment.subj_MVC = np.mean(Experiment.subj_MVC)
        Experiment.MVC_CSV['MVC_mean'] = Experiment.subj_MVC
        Experiment.MVC_CSV.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + 'MVC' + '.csv',
                                       index=False)

    else:
        Experiment.subj_MVC = 6
    trigg_outlet.push_sample(['MVC_end'])

    #  Force levels (calibrated on the subjects' MVC)
    Experiment.force_level = [0, (Experiment.subj_MVC * 30) / 100]
    Experiment.force_margin_f = [(Experiment.subj_MVC * 15) / 100, (Experiment.subj_MVC * 10) / 100]
    Experiment.force_margin_nf = [(Experiment.subj_MVC * 5) / 100, (Experiment.subj_MVC * 5) / 100]

    ### Creation of the experimental pool ####

    Experiment = Motor_reproduction_task()
    Experiment.trigg_outlet = trigg_outlet
    pygame.mouse.set_visible(False)

    ##### PRACTICE #####
    # The practice trials use the same main experiment's triggers
    # pool_creation()
    trigg_outlet.push_sample(['Pr_start'])
    if Instructions is True:
        Instr.Exp1_intro()
    if Practice_f is True:
        Practice = 1
        if Instructions is True:
            trigg_outlet.push_sample(['Pr_instr_f_start'])
            Instr.force_instruction_practice()
            trigg_outlet.push_sample(['Pr_instr_f_end'])
        Instr.ready_screen()
        for Active_Block in range(len(foreperiods_pool_PR)):
            for Active_trial in range(len(foreperiods_pool_PR[0])):
                trial_SOA = foreperiods_pool_PR[Active_Block, Active_trial]
                Trial_PreStim = Pre_stim_ITI_PR[Active_Block, Active_trial]
                Trial_force = force_pool_PR[Active_Block, Active_trial]
                Trial_feed = Feedback[0]
                Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
                Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                               index=False)

            if Active_Block == len(foreperiods_pool_PR) - 1:
                Instr.pract_end()
                # Experiment.display_text_on_screen(text_str='Good! You finished the practice',
                #                                   text_str_2='to continue, Press SPACE key')
                # Experiment.wait_for_press()
            else:
                if Practice_nf is True:
                    Practice = 1
                    if Instructions is True:
                        trigg_outlet.push_sample(['Pr_instr_nf_start'])
                        Experiment.no_force_instruction_practice()
                        trigg_outlet.push_sample(['Pr_instr_nf_end'])
                    Experiment.ready_screen()
                    trigg_outlet.push_sample(['Pr_instr_nf_start'])

    trigg_outlet.push_sample(['Pr_end'])

    ###############################

    ##### MAIN EXPERIMENT #####
    Practice = 0
    if Experiment_mood is True:
        # if Instructions is True:
        Instr.real_exp_instructions()
        Instr.ready_screen()
        trigg_outlet.push_sample(['Exp_start'])
        Nr_curr_block = 0
        for Active_Block in range(len(foreperiods_pool)):
            for Active_trial in range(len(foreperiods_pool[0])):
                trial_SOA = foreperiods_pool[Active_Block, Active_trial]
                Trial_PreStim = Pre_stim_ITI[Active_Block, Active_trial]
                Trial_force = force_pool[Active_Block, Active_trial]
                Trial_feed = Feedback[0]
                Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
                if not Only_visual:
                    Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                                   index=False)

            if Active_Block == len(foreperiods_pool) - 1:
                Instr.exp_end()
                # Experiment.display_text_on_screen(text_str='Good! You finished the experiment',
                #                                   text_str_5='to continue, Press SPACE key')
                # Experiment.wait_for_press()
            else:
                trigg_outlet.push_sample(['Break_start'])
                Nr_curr_block = Nr_curr_block + 1
                # Instr.end_block()
                Experiment.display_text_on_screen(text_str='Good! Take a break',
                                                  text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                                  text_str_5='to continue, Press SPACE key')
                Experiment.wait_for_press()
                trigg_outlet.push_sample(['Break_end'])

        Instr.thanks()
        # Experiment.display_text_on_screen(text_str='Thanks for the participation',
        #                                   text_str_2='To finish, Press SPACE key')
        # Experiment.wait_for_press()

    trigg_outlet.push_sample(['Exp_end'])
    time.sleep(3)

    # End of the experiment
    pygame.display.quit()
    pygame.quit()
    # # close the stream
    if not Only_visual:
        if not Display2_pc:
            # close the process
            Ni_collect_process.terminate()
        if app.LabRecorder_var != 0:
            s.sendall(b"stop\n")
            os.system("taskkill /f /im LabRecorder.exe")
        if app.Keyboard_var != 0:
            os.system("taskkill /f /im Keyboard.exe")

    exit()
    quit()
