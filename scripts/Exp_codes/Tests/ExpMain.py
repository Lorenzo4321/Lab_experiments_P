import Exp_intro
import Motor_task

if __name__ == '__main__':

    trigg_info = pylsl.stream_info('My_Markers', 'Markers', 1, 0, 'string', '1367D1')
    trigg_outlet = pylsl.stream_outlet(trigg_info)

    ''' RECORDING PROCEDURE'''
    mgr = multiprocessing.Manager()
    between_process_force_list = mgr.list()

    if not Only_visual and Ni_card is True:
        Ni_collect_process = multiprocessing.Process(target=Ni_data_collection, args=(between_process_force_list,))
    elif not Only_visual and Ni_card is False:
        Ni_collect_process = multiprocessing.Process(target=fake_data, args=(between_process_force_list,))

        if Display2_pc is True:
            app = App(LabRecorder_path, Keyboard_path, EEG_module_path, impedence_path, Ni_collect_process)
        else:
            app = App(LabRecorder_path, "", "", "", Ni_collect_process)

        app.root.mainloop()

        if app.Quit_var == 0:

            # message if EEG is not activated
            if app.EEGlab_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='No EEG Signal. \nWould you like to proceed?', )
                if result is False:
                    quit()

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
                s = socket.create_connection(("localhost", 22345))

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
    Experiment = Motor_reproduction_task()
    Experiment.trigg_outlet = trigg_outlet
    pygame.mouse.set_visible(False)
    if Instructions is True:
        Experiment.Exp1_intro()
    if Practice_f is True:
        Practice = 1
        if Instructions is True:
            trigg_outlet.push_sample(['instr_pr_force_start'])
            send_trigger(instr_pr_force_start)
            Experiment.force_instruction_practice()
            trigg_outlet.push_sample(['instr_pr_force_end'])
            send_trigger(instr_pr_force_end)
        Experiment.ready_screen()
        trigg_outlet.push_sample(['pr_force_start'])
        send_trigger(pr_force_start)
        for Active_Block in range(len(foreperiods_pool_PR)):
            for Active_trial in range(len(foreperiods_pool_PR[0])):
                trial_SOA = foreperiods_pool_PR[Active_Block, Active_trial]
                Trial_PreStim = Pre_stim_ITI_PR[Active_Block, Active_trial]
                Trial_force = force_pool_PR[Active_Block, Active_trial]
                Trial_feed = Feedback[0]
                Experiment.run_trial(trial_SOA, Trial_PreStim, Trial_force, Trial_feed, Active_trial, Practice)
                Experiment.CSV_df_local.to_csv(csv_output_local + str(name[0]) + '_' + str(number[0]) + '.csv',
                                               index=False)
                Experiment.CSV_df_local.to_csv(csv_output_DataAyelet + str(name[0]) + '_' + str(number[0]) + '.csv',
                                               index=False)

            if Active_Block == len(foreperiods_pool_PR) - 1:
                trigg_outlet.push_sample(['pr_noforce_end'])
                send_trigger(pr_noforce_end)
                Experiment.display_text_on_screen(text_str='Good! You finished the practice',
                                                  text_str_2='to continue, Press SPACE key')
                Experiment.wait_for_press()
            else:
                if Practice_nf is True:
                    Practice = 1
                    if Instructions is True:
                        trigg_outlet.push_sample(['instr_pr_noforce_start'])
                        send_trigger(instr_pr_noforce_start)
                        Experiment.no_force_instruction_practice()
                        trigg_outlet.push_sample(['instr_pr_noforce_end'])
                        send_trigger(instr_pr_noforce_end)
                    Experiment.ready_screen()
                    trigg_outlet.push_sample(['pr_noforce_start'])
                    send_trigger(pr_noforce_start)

    Practice = 0
    if Experiment_mood is True:
        if Instructions is True:
            Experiment.real_exp_instructions()
        Experiment.ready_screen()
        trigg_outlet.push_sample(['Exp_start'])
        send_trigger(Exp_start)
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
                    Experiment.CSV_df_local.to_csv(csv_output_DataAyelet + str(name[0]) + '_' + str(number[0]) + '.csv',
                                                   index=False)

            if Active_Block == len(foreperiods_pool) - 1:
                trigg_outlet.push_sample(['Exp_end'])
                send_trigger(Exp_end)
                Experiment.display_text_on_screen(text_str='Good! You finished the experiment',
                                                  text_str_5='to continue, Press SPACE key')
                Experiment.wait_for_press()
            else:
                trigg_outlet.push_sample(['Break_start'])
                send_trigger(Break_start)
                Nr_curr_block = Nr_curr_block + 1
                Experiment.display_text_on_screen(text_str='Good! Take a break',
                                                  text_str_2='Block ' + str(Nr_curr_block) + '/' + str(nr_blocks),
                                                  text_str_5='to continue, Press SPACE key')
                Experiment.wait_for_press()
                trigg_outlet.push_sample(['Break_end'])
                send_trigger(Break_end)

        Experiment.display_text_on_screen(text_str='Thanks for the participation',
                                          text_str_2='To finish, Press SPACE key')
        Experiment.wait_for_press()

    time.sleep(3)

    # End of the experiment
    pygame.display.quit()
    pygame.quit()
    # # close the stream
    if not Only_visual:
        # close the process
        Ni_collect_process.terminate()
        if app.LabRecorder_var != 0:
            s.sendall(b"stop\n")
            os.system("taskkill /f /im LabRecorder.exe")
        if app.Keyboard_var != 0:
            os.system("taskkill /f /im Keyboard.exe")

    exit()
    quit()
