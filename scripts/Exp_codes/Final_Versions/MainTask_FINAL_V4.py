# External packages
import time
import numpy as np
import sys,os
sys.path.append(os.getcwd())
# Experiment modules
# streams module
import force_acquisition
from force_acquisition import trigg_collection as trig_col
# experiments
from Exp_task_FINAL import ExperimentTask
# trial matrix generator
import Pool_creation as Pool
# parameters
import Parameters_FINAL as Par
# instructions
import Instructions_FINAL as Inst
# functions
import Exp_functions_FINAL as func

# from PoolCreation import force_pool, force_pool_PR, foreperiods_pool_PR, Pre_stim_ITI, foreperiods_pool, nr_blocks, Pre_stim_ITI_PR

# Choose the computer
# Display2_pc = False  # if false, you are in your personal laptop

# Visualize only visual task
Only_visual = True

# else:
#     # import the GUI
from GUI3_FINAL import App, name, number
#     # Force recording
#     from force_acquisition import ni_data_collection

# Choose the modality
Instructions = True  # False = skip the instructions
MVC_param = False   # To MVC or not to MVC, that is the question: False = skip MVC
Practice_f = False  # False = Skip the practice
Practice_nf = False  # False = Skip the practice
Experiment_mood = True  # False = Skip the experiment

# =================
# === LSL ===
# =================

''' RECORDING PROCEDURE'''
# mgr = multiprocessing.Manager()
# between_process_force_list = mgr.list()
#
# if not Only_visual:
#     if Display2_pc is True:
#         app = App(LabRecorder_path, Keyboard_path, Ni_collect_process)
#     else:
#         app = App(LabRecorder_path, "", Ni_collect_process)



# =================
# === Main experiment ===
# =================

force_level = [0, 1]

global force_pool_PR, force_pool, Pre_stim_ITI_PR, Pre_stim_ITI, foreperiods_pool_PR, foreperiods_pool

for n in range(2):
    if n == 0:
        ## PRACTICE ##
        foreperiods = [2.5]
        nr_foreperiods_block = 1  # DO NOT CHANGE IT
        nr_blocks = 2  # ONLY ODD NUMBERS
    else:
        ## REAL EXPERIMENT ##
        foreperiods = [2, 3, 4]
        nr_foreperiods_block = 1  # DO NOT CHANGE IT
        # IMPORTANT: if you use the block force condition, the numbers of blocks must be even number,
        # and half of the tot nr that you want
        # IMPORTANT: if you use the block force condition, the nr_foreperiods_block must be
        # the double of the number that you want
        nr_blocks = 2  # ONLY ODD NUMBERS

    if n == 0:
        ###### PRACTICE #######
        foreperiods_pool = np.full((1, nr_foreperiods_block), foreperiods[0])
        foreperiods_pool = np.repeat(foreperiods_pool, nr_blocks, axis=0)
        rng = np.random.default_rng()
        foreperiods_pool_PR = rng.permuted(foreperiods_pool, axis=1)
        force_pool_1 = np.full((nr_blocks // len(force_level), foreperiods_pool.shape[1]), force_level[0])
        force_pool_2 = np.full((nr_blocks // len(force_level), foreperiods_pool.shape[1]), force_level[1])
        # if Practice_f is True and Practice_nf is False:
        #     force_pool_PR = force_pool_2
        # if Practice_f is False and Practice_nf is True:
        #     force_pool_PR = force_pool_1
        # if Practice_f is True and Practice_nf is False:
        force_pool_PR = np.vstack((force_pool_2, force_pool_1))
        #
        Pre_stim_ITI_PR = np.full((nr_blocks, foreperiods_pool_PR.shape[1]), 1.5)
    else:
        ###### REAL EXPERIMENT #######
        foreperiod_pool_1 = np.full((1, nr_foreperiods_block), foreperiods[0])
        foreperiod_pool_2 = np.full((1, nr_foreperiods_block), foreperiods[1])
        foreperiod_pool_3 = np.full((1, nr_foreperiods_block), foreperiods[2])
        foreperiods_pool = np.hstack((foreperiod_pool_1, foreperiod_pool_2, foreperiod_pool_3))
        foreperiods_pool = np.repeat(foreperiods_pool, nr_blocks, axis=0)
        rng = np.random.default_rng()
        foreperiods_pool = rng.permuted(foreperiods_pool, axis=1)
        force_pool_1 = np.full((nr_blocks // len(force_level), foreperiods_pool.shape[1]), force_level[0])
        force_pool_2 = np.full((nr_blocks // len(force_level), foreperiods_pool.shape[1]), force_level[1])
        force_pool = np.vstack((force_pool_1, force_pool_2))
        np.random.shuffle(force_pool)
        Pre_stim_ITI = np.full((nr_blocks, foreperiods_pool.shape[1]), 1.5)


nr_MVC = 3
MVC_window = 5
MVC_threshold = 0.5  # what is the limited force to be considered a press


for n in range(nr_MVC):
    foreperiods = [2, 3, 4]
    nr_foreperiods_block = 4  # DO NOT CHANGE IT
    nr_blocks = 14  # ONLY ODD NUMBERS


Experiment = ExperimentTask()

''' 
@@@@@@@@@@@@@@@@@@@@@@@@
EXPERIMENT START
@@@@@@@@@@@@@@@@@@@@@@@@
'''

# =================
# === MVC task ===
# =================

# if MVC_param is True:
#     trig_col('MVC_start')
#     MVC_trial_num = 1
#     trig_col('MVC_instr_start')
#     if Instructions is True:
#         Inst.mvc_instructions()
#     trig_col('MVC_instr_end')
#     for i in range(nr_MVC):
#         MVC_task.MVC_trial(MVC_trial_num)
#         MVC_task.MVC_CSV['MVC' + str(i+1)] = MVC_task.subj_MVC[i]
#         MVC_trial_num += 1
#     MVC_task.subj_MVC = np.mean(MVC_task.subj_MVC)
#     MVC_task.MVC_CSV['MVC_mean'] = MVC_task.subj_MVC
#     # MVC_task.MVC_CSV.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + 'MVC' + '.csv',
#     #                                index=False)
#
# else:
#     MVC_task.subj_MVC = 6
#     trig_col('MVC_end')
#
# #  Force levels (calibrated on the subjects' MVC)
# MVC_task.force_level = [0, (MVC_task.subj_MVC * 30) / 100]
# MVC_task.force_margin_f = [(MVC_task.subj_MVC * 15) / 100, (MVC_task.subj_MVC * 10) / 100]
# MVC_task.force_margin_nf = [(MVC_task.subj_MVC * 5) / 100, (MVC_task.subj_MVC * 5) / 100]
#
# # =================
# # === Practice ===
# # =================
#
# # The practice trials use the same main experiment's triggers
# # pool_creation()
# trig_col('Pr_start')
# if Instructions is True:
#     Inst.exp1_intro()
# if Practice_f is True:
#     Practice = 1
#     if Instructions is True:
#         trig_col('Pr_instr_f_start')
#         Inst.force_instruction_practice()
#         trig_col('Pr_instr_f_end')
#     Inst.ready_screen()
#     # iterations of the practice trials
#     for Active_Block in range(len(foreperiods_pool_PR)):
#         for Active_trial in range(len(foreperiods_pool_PR[0])):
#             trial_SOA = foreperiods_pool_PR[Active_Block, Active_trial]
#             Trial_PreStim = Pool.Pre_stim_ITI_PR[Active_Block, Active_trial]
#             Trial_force = Pool.force_pool_PR[Active_Block, Active_trial]
#             Trial_feed = Par.Feedback[0]
#             if Only_visual is False:
#                 MotorReproductionTask.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
#                 # MotorReproductionTask.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
#                 #                                index=False)
#             else:
#                 OnlyStimuli.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
#
#         if Active_Block == len(Pool.foreperiods_pool_PR) - 1:
#             Inst.pract_end()
#         else:
#             if Practice_nf is True:
#                 Practice = 1
#                 if Instructions is True:
#                     trig_col('Pr_instr_nf_start')
#                     Inst.no_force_instruction_practice()
#                     trig_col('Pr_instr_nf_end')
#                 Inst.ready_screen()
#                 trig_col('Pr_instr_nf_start')
#
# trig_col('Pr_end')

Practice = 0
if Experiment_mood is True:
    if Instructions is True:
        Experiment.exp1_intro()
        Experiment.ready_screen()
    trig_col('Exp_start')
    Nr_curr_block = 0
    # iterations of the main experiment trials
    for Active_Block in range(len(foreperiods_pool)):
        for Active_trial in range(len(foreperiods_pool)):
            trial_SOA = foreperiods_pool[Active_Block, Active_trial]
            Trial_PreStim = Pre_stim_ITI[Active_Block, Active_trial]
            Trial_force = force_pool[Active_Block, Active_trial]
            Trial_feed = Par.Feedback[0]
            if Only_visual is False:
                Experiment.run_trial_HBFS(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
            else:
                Experiment.run_trial_OnlyStimuli(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)

        if Active_Block == len(foreperiods_pool) - 1:
            Inst.exp_end()
        else:
            trig_col('Break_start')
            Nr_curr_block = Nr_curr_block + 1
            Experiment.end_block(Nr_curr_block, nr_blocks)
            # func.Instructions.display_text_on_screen(text_str='Good! Take a break',
            #                                    text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
            #                                    text_str_5='to continue, Press SPACE key')
            # func.Instructions.end_block(Nr_curr_block, nr_blocks)
            # func.TaskFunctions.display_text_on_screen(text_str='Good! Take a break',
            #                                   text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
            #                                   text_str_5='to continue, Press SPACE key')
            func.TaskFunctions.wait_for_press()
            trig_col('Break_end')
        # Inst.thanks()
    trig_col('Exp_end')
    time.sleep(3)

# func.quit_exp()


