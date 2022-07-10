for n in range(2):
    if n == 0:
        ###### PRACTICE #######
        foreperiods = [3]
        nr_foreperiods_block = 1  # nr trials each block. IMPORTANT: it must be an even number
        nr_blocks = 1  # nr blocks. Each force level is separated per condition (separated by breaks)
    else:
        ###### REAL EXPERIMENT #######
        foreperiods = [2, 4]
        ## IMPORTANT: if you use the block force condition, the numbers of blocks must be even number, and half of the tot nr that you want
        ## IMPORTANT: if you use the block force condition, the nr_foreperiods_block must be the double of the number that you want
        nr_foreperiods_block = 4  # nr trials each block. IMPORTANT: it must be an even number
        nr_blocks = 4      # nr blocks. Each force level is separated per condition (separated by breaks)

    if n == 0:
        # practice
        force_pool_PR  = np.zeros((len(np.repeat(force_level, nr_blocks)), len(np.repeat(foreperiods, nr_foreperiods_block))))
        foreperiods_pool_PR = np.zeros((len(np.repeat(force_level, nr_blocks)), len(np.repeat(foreperiods, nr_foreperiods_block))))
        Pre_stim_ITI_PR = np.random.uniform(jit_low, jit_high, (nr_blocks, len(foreperiods)*len(force_level)*nr_foreperiods_block))
        Reproduction_ITI_PR = np.random.uniform(rep_jit_low, rep_jit_high, (nr_blocks, len(foreperiods)*len(force_level)*nr_foreperiods_block))
        for i in range(nr_blocks):
            Cond_Foreperiod = np.array([])
            Cond_Force = np.array([])
            for c in range(len(foreperiods)):
                force_rep = np.repeat(force_level[c], len(foreperiods))
                foreperiods = np.array(foreperiods)
                Pair_cond = np.vstack((foreperiods, force_rep))
                Cond_Foreperiod = np.append(Cond_Foreperiod, Pair_cond[0,:])
                Cond_Force = np.append(Cond_Force, Pair_cond[1,:])
            Cond_Block = np.vstack((Cond_Foreperiod, Cond_Force))
            Cond_Block = np.repeat(Cond_Block, nr_foreperiods_block, axis=1)
            if not Random_force:
                foreperiods_pool_PR[i, :] = Cond_Block[0, :]
                force_pool_PR[i, :] = Cond_Block[1, :]
            else:
                np.random.shuffle(np.transpose(Cond_Block))
                foreperiods_pool_PR[i, :] = Cond_Block[0, :]
                force_pool_PR[i, :] = Cond_Block[1, :]
    else:
        # experiment
        foreperiods_pool = np.zeros((nr_blocks, len(foreperiods)*len(force_level)*nr_foreperiods_block))
        force_pool  = np.zeros((nr_blocks, len(foreperiods)*len(force_level)*nr_foreperiods_block))
        if Random_force:
            Pre_stim_ITI = np.random.uniform(jit_low, jit_high, (nr_blocks, len(foreperiods)*len(force_level)*nr_foreperiods_block))
            Reproduction_ITI = np.random.uniform(rep_jit_low, rep_jit_high, (nr_blocks, len(foreperiods)*len(force_level)*nr_foreperiods_block))
        else:
            Pre_stim_ITI = np.random.uniform(jit_low, jit_high, (nr_blocks*len(force_level), len(foreperiods)*nr_foreperiods_block))
            Reproduction_ITI = np.random.uniform(rep_jit_low, rep_jit_high, (nr_blocks*len(force_level), len(foreperiods)*nr_foreperiods_block))
        for i in range(nr_blocks):
            Cond_Foreperiod = np.array([])
            Cond_Force = np.array([])
            for c in range(len(force_level)):
                force_rep = np.repeat(force_level[c], len(foreperiods))
                foreperiods = np.array(foreperiods)
                Pair_cond = np.vstack((foreperiods, force_rep))
                Cond_Foreperiod = np.append(Cond_Foreperiod, Pair_cond[0,:])
                Cond_Force = np.append(Cond_Force, Pair_cond[1,:])
            Cond_Block = np.vstack((Cond_Foreperiod, Cond_Force))
            if Random_force:
                Cond_Block = np.repeat(Cond_Block, nr_foreperiods_block, axis=1)
                np.random.shuffle(np.transpose(Cond_Block))
                foreperiods_pool[i, :] = Cond_Block[0, :]
                force_pool[i, :] = Cond_Block[1, :]
            else:
                # initialize the middle index with the length of first half
                middle_index = len(foreperiods)
                first_half = Cond_Block[:, :middle_index]
                sec_half = Cond_Block[:, middle_index:]
                Cond_Block_1st = np.repeat(first_half, nr_foreperiods_block, axis=1)
                Cond_Block_2nd = np.repeat(sec_half, nr_foreperiods_block, axis=1)
                foreperiods_pool[i, :] = Cond_Block[0, :]
                force_pool[i, :] = Cond_Block[1, :]
