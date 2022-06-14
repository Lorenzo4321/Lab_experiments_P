# External packages
import random
import numpy as np
import matplotlib.pyplot as plt


# Choose the modality
Fix_cond_block = False
# Choose the composition of your experiment
# foreperiods = 2.5
foreperiods = [2.5, 4]
nr_foreperiods_block = 5  # nr trials each block. IMPORTANT: it must be an even number
nr_blocks = 3  # nr blocks. Each force level is separated per condition (separated by breaks)
# force
force_level = [0.7, 1.5]
# nr_force_block = 2  # nr force levels each block. IMPORTANT: it must be an even number
force_range = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
time_in_range = 0.1

# Choose the jitter between the fixation and the stimulus start
jit_low = 0.7
jit_high = 1.3
# Choose the jitter of the intervals to reproduce
rep_jit_low = 2
rep_jit_high = 5


foreperiods_pool = np.zeros((nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))
Pre_stim_ITI = np.random.uniform(0.7, 1.3, nr_blocks*len(np.repeat(foreperiods, nr_foreperiods_block)))
Pre_stim_ITI = np.resize(Pre_stim_ITI,(nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))


if Fix_cond_block is True:  # in this case the blocks must be an even number
    force_pool = np.zeros((len(np.repeat(force_level, nr_blocks)), len(np.repeat(foreperiods, nr_foreperiods_block))))
    foreperiods_pool = np.zeros((len(np.repeat(force_level, nr_blocks)), len(np.repeat(foreperiods, nr_foreperiods_block))))
    Pre_stim_ITI = np.random.uniform(jit_low, jit_high, len(np.repeat(force_level, nr_blocks)) * len(np.repeat(foreperiods, nr_foreperiods_block)))
    Pre_stim_ITI = np.resize(Pre_stim_ITI, (len(np.repeat(force_level, nr_blocks)), len(np.repeat(foreperiods, nr_foreperiods_block))))
    Reproduction_ITI = np.random.uniform(rep_jit_low, rep_jit_high, len(np.repeat(force_level, nr_blocks)) * len(np.repeat(foreperiods, nr_foreperiods_block)))
    Reproduction_ITI = np.resize(Reproduction_ITI, (len(np.repeat(force_level, nr_blocks)), len(np.repeat(foreperiods, nr_foreperiods_block))))

    plt.hist(Reproduction_ITI, bins=10)
    plt.show()

    force_rep = np.repeat(force_level, nr_blocks)
    random.shuffle(force_rep)
    for i in range(len(force_rep)):
        For_block = np.repeat(foreperiods, nr_foreperiods_block)
        random.shuffle(For_block)
        Force_block = np.resize(force_rep[i], len(For_block))
        Cond_block = np.vstack((For_block, Force_block))
        foreperiods_pool[i, :] = Cond_block[0, :]
        force_pool[i, :] = Cond_block[1, :]
else:

    force_pool = np.zeros((nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))
    foreperiods_pool = np.zeros((nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))
    Pre_stim_ITI = np.random.uniform(jit_low, jit_high, nr_blocks * len(np.repeat(foreperiods, nr_foreperiods_block)))
    Pre_stim_ITI = np.resize(Pre_stim_ITI, (nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))
    for i in  range(nr_blocks):
       For_block = np.repeat(foreperiods, nr_foreperiods_block)
       force_rep = np.repeat(force_level, nr_foreperiods_block/2)
       Force_block = np.resize(force_rep, len(For_block))
       Cond_block = np.vstack((For_block, Force_block))
       np.random.shuffle(np.transpose(Cond_block))
       foreperiods_pool[i, :] = Cond_block[0, :]
       force_pool[i, :] = Cond_block[1, :]


## Create random sample before the intervals

# s = np.random.uniform(0.7, 1.3, 400)
# count, bins, ignored = plt.hist(s, 15, density=True)
# plt.plot(bins, np.ones_like(bins), linewidth=2, color='r')
plt.    
plt.show()






