# External packages
import random
import numpy as np
# import sklearn as skl
# from sklearn.utils import shuffle
import matplotlib.pyplot as plt

#  Force levels (use standard force level)

force_level = [1, 3]
force_margin_f = [2, 4]

# force_margin_f = 1
# force_margin_nf = 0.5

# Choose the jitter between the fixation and the stimulus start
jit_low = 1.5
jit_high = 2
# Choose the jitter of the intervals to reproduce
rep_jit_low = 2
rep_jit_high = 5

# Experimental arrays
force_pool = []
force_pool_PR = []
lim_force_pool = []
lim_force_pool_PR = []
intervals_pool = []
intervals_pool_PR = []
Pre_stim_ITI_PR = []
Pre_stim_ITI = []
nr_blocks = []

''' PRACTICE '''

intervals = [1.7]
nr_intervals_block = 6  # DO NOT CHANGE IT
nr_blocks = 1  # ONLY ODD NUMBERS

intervals_pool = np.full((1, nr_intervals_block), intervals[0])
intervals_pool = np.repeat(intervals_pool, nr_blocks, axis=0)
rng = np.random.default_rng()
intervals_pool_PR = rng.permuted(intervals_pool, axis=1)
force_pool_2 = np.full((nr_blocks // len(Experiment.force_level), intervals_pool_PR.shape[1]),
                       Experiment.force_level[1])
force_pool_PR = force_pool_2
lim_force_pool_PR = np.random.randn(*force_pool_PR.shape)
lim_force_pool_PR[:, :] = force_pool_PR[:, :]
lim_force_pool_PR[lim_force_pool_PR == Experiment.force_level[1]] = Experiment.force_margin_f[1]
Pre_stim_ITI_PR = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool_PR.shape[1])
Pre_stim_ITI_PR = np.reshape(Pre_stim_ITI_PR, (nr_blocks, intervals_pool_PR.shape[1]))
''' REAL EXPERIMENT '''
intervals = [1, 2, 3]
nr_intervals_block = 4  # DO NOT CHANGE IT
nr_blocks = 2  # ONLY ODD NUMBER

intervals_pool_1 = np.full((1, nr_intervals_block), intervals[0])
intervals_pool_2 = np.full((1, nr_intervals_block), intervals[1])
intervals_pool_3 = np.full((1, nr_intervals_block), intervals[2])
intervals_pool = np.hstack((intervals_pool_1, intervals_pool_2, intervals_pool_3))
intervals_pool = np.repeat(intervals_pool, nr_blocks, axis=0)
rng = np.random.default_rng()
intervals_pool = rng.permuted(intervals_pool, axis=1)
force_pool_1 = np.full((nr_blocks // len(Experiment.force_level), intervals_pool.shape[1]),
                       Experiment.force_level[0])
force_pool_2 = np.full((nr_blocks // len(Experiment.force_level), intervals_pool.shape[1]),
                       Experiment.force_level[1])
force_pool = np.vstack((force_pool_1, force_pool_2))
np.random.shuffle(force_pool)
lim_force_pool = np.random.randn(*force_pool.shape)
lim_force_pool[:, :] = force_pool[:, :]
lim_force_pool[lim_force_pool == Experiment.force_level[0]] = Experiment.force_margin_f[0]
lim_force_pool[lim_force_pool == Experiment.force_level[1]] = Experiment.force_margin_f[1]
Pre_stim_ITI = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool.shape[1])
Pre_stim_ITI = np.reshape(Pre_stim_ITI, (nr_blocks, intervals_pool.shape[1]))

