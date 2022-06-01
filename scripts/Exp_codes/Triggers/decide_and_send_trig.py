def decide_and_send_trig(stimulus_type, duration):
    #
    # stimuli:
    ### POSITIVE = 0; NEGATIVE = 1; NEUTRAL = 2
    #
    # durations:
    ### 1-7 (shortest to longest)

    trigger_str = "1"

    if stimulus_type == stim_type_dict["POSITIVE_STIM"]:
        # stim_trig = var.POSITIVE_STIM
        trigger_str += CODE_POS

    elif stimulus_type == stim_type_dict["NEGATIVE_STIM"]:
        # stim_trig = var.NEGATIVE_STIM
        trigger_str += CODE_NEG

    elif stimulus_type == stim_type_dict["NEUTRAL_STIM"]:
        # stim_trig = var.NEGATIVE_STIM
        trigger_str += CODE_NEU

    trigger_str += stim_dur_dict[duration]

    sendTrigger(trigger_str)

#	print("decide_and_send_trig function summary:\n" +
#		"Type:" + str(stimulus_type) +
#		"\nDuration: " + str(duration) +
#		"\nA trigger was sent: " + str(trigger_str)
#		)


#print("sending experiment start trigger")

sendTrigger(var.EXPERIMENT_START)
