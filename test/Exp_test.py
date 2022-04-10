# External packages

# Experiment classes
import test.ForceExperimentsClass
from ForceExperimentsClass import Parameters, Display

# Choose the computer
at_lab = True
EEG_pc = True

# Choose the modality
Fix_cond_block = True  # True = condition blocked in each block; False = condition randomized in each block
Practice_mood = False  # False = Skip the practice
Instructions = False  # False = skip the instructions

# Screen
Full_screen = False
WIDTH = 1400
HEIGHT = 700
size = WIDTH, HEIGHT

## experiment variables:
# Choose the composition of your experiment
foreperiods = [2]
nr_foreperiods_block = 2  # nr trials each block
nr_blocks = 2  # nr blocks (separated by breaks)

# Stimuli parameters
Stimulus_length = 0.1
disc_response_delay = 1.5
fixation_time = 1  # amount of time the fixation point is displayed
After_fixation_time = 1  # period of time between the fixation point and the first circle
inter_trial_delay = 0.5  # delay between end of trial and fixation of the next trial.
response_time = 4
after_response_time = 0.02



if __name__ == '__main__':

    '''
fvfv
    '''
    Parameters(Full_screen, size)

#  Main function collecting all the other functions useful for a trial
 #   Does_he_want_out()  # checks if ESCAPE was pressed
#    if Pr == 0:
#        self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(0)
#    else:
#        self.CSV_df_local.loc[self.total_trial_num, 'Practice'] = str(1)

    Display.fixation_display()
 #   self.CSV_df_local.loc[self.total_trial_num, 'Condition'] = 'Sensor/Button'
 #   self.CSV_df_local.loc[self.total_trial_num, 'Foreperiod'] = str(Foreperiod)
 #   self.CSV_df_local.loc[self.total_trial_num, 'Trial_start'] = pylsl.local_clock()
 #   self.trigg_outlet.push_sample(['trial_start'])
    # Inter trial delay
    self.wait_code()
    # Fixation display
    self.Fixation_display()
    # Fix to stim delay
    self.wait_code()
    self.stimuli_display()
    self.wait_code()
    self.stimuli_display()
    # response window
    self.response_display()
    # after response window
    self.wait_code()
    self.CSV_df_local.loc[self.total_trial_num, 'Trial_end'] = pylsl.local_clock()
    self.trigg_outlet.push_sample(['trial_end'])



    '''

    Experiment = Motor_reproduction_task()
    pygame.mouse.set_visible(False)
    Experiment.trigg_outlet = trigg_outlet

    if Practice_mood is True:
        Practice = 1
    else:
        Practice = 0

    if Instructions:
        Experiment.Exp_instruction(Practice)

    trigg_outlet.push_sample(['Exp_start'])

    for Active_Block in range(len(foreperiods_pool)):
        for Active_trial in range(len(foreperiods_pool[0])):
            trial_SOA = foreperiods_pool[Active_Block, Active_trial]
            trial_Pre_SOA = foreperiods_pool[Active_Block, Active_trial]
            Experiment.run_trial(trial_SOA, Practice)
        if Active_Block == len(foreperiods_pool) - 1:
            Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                              text_str_2='To finish, Press SPACE key')
            Experiment.wait_for_press()
        else:
            Experiment.display_text_on_screen(text_str='Good! Take a break',
                                              text_str_2='to continue, Press SPACE key')
            Experiment.wait_for_press()

    trigg_outlet.push_sample(['Exp_end'])
    time.sleep(1)

    # create CSV
    name, number = str(name[0]), str(number[0])
    Experiment.CSV_df_local.to_csv(csv_output_path + name + '_' + number + 'local.csv', index=False)
    exit()
    quit()
    
'''
