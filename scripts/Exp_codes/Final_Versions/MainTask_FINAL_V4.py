# External packages
import time
import pygame
import tkinter as tk
from tkinter import messagebox
import multiprocessing
import socket
import numpy as np
# Experiment packages
import Instructions_FINAL
import force_acquisition
import Exp_task_FINAL
import Pool_creation

# Choose the computer
Display2_pc = False  # if false, you are in your personal laptop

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



if __name__ == '__main__':

    # =================
    # === LSL ===
    # =================

    # import the trigger stream
    # trigg_info = pylsl.stream_info('My_Markers', 'Markers', 1, 0, 'string', '1367D1')
    # trigg_outlet = pylsl.stream_outlet(trigg_info)

    ''' RECORDING PROCEDURE'''
    mgr = multiprocessing.Manager()
    between_process_force_list = mgr.list()

    if not Only_visual:
        if Display2_pc is True:
            app = App(LabRecorder_path, Keyboard_path, Ni_collect_process)
        else:
            app = App(LabRecorder_path, "", Ni_collect_process)


    ''' 
    @@@@@@@@@@@@@@@@@@@@@@@@
    EXPERIMENT START
    @@@@@@@@@@@@@@@@@@@@@@@@
    '''

    Instr = Instructions_FINAL.Exp_instr()
    Exp_mvc = Exp_task_FINAL.mvc_task()

    ###############################
    ##### MVC TASK #####

    if MVC_param is True:
        force_acquisition.trigg_collection(['MVC_start'])
        MVC_trial_num = 1
        force_acquisition.trigg_collection(['MVC_instr_start'])
        Instr.mvc_instructions()
        force_acquisition.trigg_collection(['MVC_instr_end'])
        for i in range(nr_MVC):
            Exp_mvc.MVC_trial(MVC_trial_num)
            Exp_mvc.MVC_CSV['MVC' + str(i+1)] = Exp_mvc.subj_MVC[i]
            MVC_trial_num += 1
        Exp_mvc.subj_MVC = np.mean(Exp_mvc.subj_MVC)
        Exp_mvc.MVC_CSV['MVC_mean'] = Exp_mvc.subj_MVC
        Exp_mvc.MVC_CSV.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + 'MVC' + '.csv',
                                       index=False)

    else:
        Exp_mvc.subj_MVC = 6
    force_acquisition.trigg_collection(['MVC_end'])

    #  Force levels (calibrated on the subjects' MVC)
    Exp_mvc.force_level = [0, (Exp_mvc.subj_MVC * 30) / 100]
    Exp_mvc.force_margin_f = [(Exp_mvc.subj_MVC * 15) / 100, (Exp_mvc.subj_MVC * 10) / 100]
    Exp_mvc.force_margin_nf = [(Exp_mvc.subj_MVC * 5) / 100, (Exp_mvc.subj_MVC * 5) / 100]

    ### Creation of the experimental pool ####

    Exp_HBFS = Exp_task_FINAL.Motor_reproduction_task()

    pygame.mouse.set_visible(False)

    ##### PRACTICE #####
    # The practice trials use the same main experiment's triggers
    # pool_creation()
    force_acquisition.trigg_collection(['Pr_start'])
    if Instructions is True:
        Instr.Exp1_intro()
    if Practice_f is True:
        Practice = 1
        if Instructions is True:
            force_acquisition.trigg_collection(['Pr_instr_f_start'])
            Instr.force_instruction_practice()
            force_acquisition.trigg_collection(['Pr_instr_f_end'])
        Instr.ready_screen()
        for Active_Block in range(len(foreperiods_pool_PR)):
            for Active_trial in range(len(foreperiods_pool_PR[0])):
                trial_SOA = foreperiods_pool_PR[Active_Block, Active_trial]
                Trial_PreStim = Pre_stim_ITI_PR[Active_Block, Active_trial]
                Trial_force = force_pool_PR[Active_Block, Active_trial]
                Trial_feed = Feedback[0]
                Exp_HBFS.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
                Exp_HBFS.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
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
                        force_acquisition.trigg_collection(['Pr_instr_nf_start'])
                        Exp_HBFS.no_force_instruction_practice()
                        force_acquisition.trigg_collection(['Pr_instr_nf_end'])
                    Exp_HBFS.ready_screen()
                    force_acquisition.trigg_collection(['Pr_instr_nf_start'])

    force_acquisition.trigg_collection(['Pr_end'])

    ###############################

    ##### MAIN EXPERIMENT #####
    Practice = 0
    if Experiment_mood is True:
        # if Instructions is True:
        Instr.real_exp_instructions()
        Instr.ready_screen()
        force_acquisition.trigg_collection(['Exp_start'])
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
                force_acquisition.trigg_collection(['Break_start'])
                Nr_curr_block = Nr_curr_block + 1
                # Instr.end_block()
                Experiment.display_text_on_screen(text_str='Good! Take a break',
                                                  text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                                  text_str_5='to continue, Press SPACE key')
                Experiment.wait_for_press()
                force_acquisition.trigg_collection(['Break_end'])

        Instr.thanks()
        # Experiment.display_text_on_screen(text_str='Thanks for the participation',
        #                                   text_str_2='To finish, Press SPACE key')
        # Experiment.wait_for_press()

    force_acquisition.trigg_collection(['Exp_end'])
    time.sleep(3)

    Exp_task_FINAL.Task_functions.quit_exp()

