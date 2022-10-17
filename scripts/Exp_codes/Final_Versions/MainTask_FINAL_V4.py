# External packages
import time
import numpy as np


# Experiment modules
# streams module
import force_acquisition
from force_acquisition import trigg_collection as trig_col
# experiments
from Exp_task_FINAL import MotorReproductionTask, MVC_task, OnlyStimuli
# trial matrix generator
import Pool_creation as Pool
# parameters
import Parameters_FINAL as Par
# instructions
import Instructions_FINAL as Inst
# functions
import Exp_functions_FINAL as func


# Choose the computer
Display2_pc = False  # if false, you are in your personal laptop

# Visualize only visual task
Only_visual = True

# else:
#     # import the GUI
#     from GUI3_FINAL import App, name, number
#     # Force recording
#     from force_acquisition import ni_data_collection

# Choose the modality
Instructions = False  # False = skip the instructions
Practice_f = False  # False = Skip the practice
Practice_nf = False  # False = Skip the practice
Experiment_mood = True  # False = Skip the experiment
MVC_param = False   # To MVC or not to MVC, that is the question: False = skip MVC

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

''' 
@@@@@@@@@@@@@@@@@@@@@@@@
EXPERIMENT START
@@@@@@@@@@@@@@@@@@@@@@@@
'''
if __name__ == '__main__':

    # =================
    # === MVC task ===
    # =================

    if MVC_param is True:
        trig_col('MVC_start')
        MVC_trial_num = 1
        trig_col('MVC_instr_start')
        if Instructions is True:
            Inst.mvc_instructions()
        trig_col('MVC_instr_end')
        for i in range(nr_MVC):
            MVC_task.MVC_trial(MVC_trial_num)
            MVC_task.MVC_CSV['MVC' + str(i+1)] = MVC_task.subj_MVC[i]
            MVC_trial_num += 1
        MVC_task.subj_MVC = np.mean(MVC_task.subj_MVC)
        MVC_task.MVC_CSV['MVC_mean'] = MVC_task.subj_MVC
        # MVC_task.MVC_CSV.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + 'MVC' + '.csv',
        #                                index=False)

    else:
        MVC_task.subj_MVC = 6
    force_acquisition.trigg_collection('MVC_end')

    #  Force levels (calibrated on the subjects' MVC)
    MVC_task.force_level = [0, (MVC_task.subj_MVC * 30) / 100]
    MVC_task.force_margin_f = [(MVC_task.subj_MVC * 15) / 100, (MVC_task.subj_MVC * 10) / 100]
    MVC_task.force_margin_nf = [(MVC_task.subj_MVC * 5) / 100, (MVC_task.subj_MVC * 5) / 100]

    # =================
    # === Practice ===
    # =================

    # The practice trials use the same main experiment's triggers
    # pool_creation()
    trig_col('Pr_start')
    if Instructions is True:
        Inst.exp1_intro()
    if Practice_f is True:
        Practice = 1
        if Instructions is True:
            trig_col('Pr_instr_f_start')
            Inst.force_instruction_practice()
            trig_col('Pr_instr_f_end')
        Inst.ready_screen()
        # iterations of the practice trials
        for Active_Block in range(len(Pool.foreperiods_pool_PR)):
            for Active_trial in range(len(Pool.foreperiods_pool_PR[0])):
                trial_SOA = Pool.foreperiods_pool_PR[Active_Block, Active_trial]
                Trial_PreStim = Pool.Pre_stim_ITI_PR[Active_Block, Active_trial]
                Trial_force = Pool.force_pool_PR[Active_Block, Active_trial]
                Trial_feed = Par.Feedback[0]
                if Only_visual is False:
                    MotorReproductionTask.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
                    # MotorReproductionTask.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                    #                                index=False)
                else:
                    OnlyStimuli.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)

            if Active_Block == len(Pool.foreperiods_pool_PR) - 1:
                Inst.pract_end()
            else:
                if Practice_nf is True:
                    Practice = 1
                    if Instructions is True:
                        trig_col('Pr_instr_nf_start')
                        Inst.no_force_instruction_practice()
                        trig_col('Pr_instr_nf_end')
                    Inst.ready_screen()
                    trig_col('Pr_instr_nf_start')

    trig_col('Pr_end')

    # =================
    # === Main experiment ===
    # =================

    Practice = 0
    if Experiment_mood is True:
        if Instructions is True:
            Inst.real_exp_instructions()
            Inst.ready_screen()
        trig_col('Exp_start')
        Nr_curr_block = 0
        # iterations of the main experiment trials
        for Active_Block in range(len(Pool.foreperiods_pool)):
            for Active_trial in range(len(Pool.foreperiods_pool[0])):
                trial_SOA = Pool.foreperiods_pool[Active_Block, Active_trial]
                Trial_PreStim = Pool.Pre_stim_ITI[Active_Block, Active_trial]
                Trial_force = Pool.force_pool[Active_Block, Active_trial]
                Trial_feed = Par.Feedback[0]
                if Only_visual is False:
                    MotorReproductionTask.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
                else:
                    OnlyStimuli()
                        # .run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)

                if not Only_visual:
                    MotorReproductionTask.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                                   index=False)

            if Active_Block == len(Pool.foreperiods_pool) - 1:
                Inst.exp_end()
            else:
                trig_col('Break_start')
                Nr_curr_block = Nr_curr_block + 1
                # Instr.end_block()
                func.display_text_on_screen(text_str='Good! Take a break',
                                                  text_str_2='Block ' + str(Nr_curr_block) + '/' + str(Pool.nr_blocks),
                                                  text_str_5='to continue, Press SPACE key')
                func.wait_for_press()
                trig_col('Break_end')

        # Inst.thanks()

    trig_col('Exp_end')
    time.sleep(3)

    func.quit_exp()



