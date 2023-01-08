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

Pre_stim_ITI = []
Pre_stim_ITI_PR = []
force_pool_PR = []
force_pool = []
lim_force_pool_PR = []
lim_force_pool = []

for n in range(2):
    if n == 0:
        ''' PRACTICE '''
        intervals = [2.5]
        nr_intervals_block = 1  # DO NOT CHANGE IT
        nr_blocks = 2  # ONLY ODD NUMBERS
    else:
        ''' REAL EXPERIMENT '''
        intervals = [2, 3, 4]
        nr_intervals_block = 4  # DO NOT CHANGE IT
        '''
        # IMPORTANT: if you uPse the block force condition, the numbers of blocks must be even number,
        # and half of the tot nr that you want
        # IMPORTANT: if you use the block force condition, the nr_intervals_block must be the double
        # of the number that you want
        '''
        nr_blocks = 6  # ONLY ODD NUMBER

    if n == 0:
        ''' PRACTICE '''
        intervals_pool = np.full((1, nr_intervals_block), intervals[0])
        intervals_pool = np.repeat(intervals_pool, nr_blocks, axis=0)
        rng = np.random.default_rng()
        intervals_pool_PR = rng.permuted(intervals_pool, axis=1)
        force_pool_1 = np.full((nr_blocks // len(force_level), intervals_pool_PR.shape[1]),
                               force_level[0])
        force_pool_2 = np.full((nr_blocks // len(force_level), intervals_pool_PR.shape[1]),
                               force_level[1])
        force_pool_PR = np.vstack((force_pool_2, force_pool_1))
        lim_force_pool_PR = np.random.randn(*force_pool_PR.shape)
        lim_force_pool_PR[:, :] = force_pool_PR[:, :]
        lim_force_pool_PR[lim_force_pool_PR == force_level[0]] = force_margin_f[0]
        lim_force_pool_PR[lim_force_pool_PR == force_level[1]] = force_margin_f[1]
        Pre_stim_ITI_PR = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool_PR.shape[1])
        Pre_stim_ITI_PR = np.reshape(Pre_stim_ITI_PR, (nr_blocks, intervals_pool_PR.shape[1]))
    else:
        ''' REAL EXPERIMENT '''
        intervals_pool_1 = np.full((1, nr_intervals_block), intervals[0])
        intervals_pool_2 = np.full((1, nr_intervals_block), intervals[1])
        intervals_pool_3 = np.full((1, nr_intervals_block), intervals[2])
        intervals_pool = np.hstack((intervals_pool_1, intervals_pool_2, intervals_pool_3))
        intervals_pool = np.repeat(intervals_pool, nr_blocks, axis=0)
        rng = np.random.default_rng()
        intervals_pool = rng.permuted(intervals_pool, axis=1)
        force_pool_1 = np.full((nr_blocks // len(force_level), intervals_pool.shape[1]),
                               force_level[0])
        force_pool_2 = np.full((nr_blocks // len(force_level), intervals_pool.shape[1]),
                               force_level[1])
        force_pool = np.vstack((force_pool_1, force_pool_2))
        np.random.shuffle(force_pool)
        lim_force_pool = np.random.randn(*force_pool.shape)
        lim_force_pool[:, :] = force_pool[:, :]
        lim_force_pool[lim_force_pool == force_level[0]] = force_margin_f[0]
        lim_force_pool[lim_force_pool == force_level[1]] = force_margin_f[1]
        Pre_stim_ITI = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool.shape[1])
        Pre_stim_ITI = np.reshape(Pre_stim_ITI, (nr_blocks, intervals_pool.shape[1]))

# for n in range(2):
#     if n == 0:
#         ''' PRACTICE '''
#         intervals = [2.5]
#         nr_intervals_block = 6  # DO NOT CHANGE IT
#         nr_blocks = 4  # ONLY ODD NUMBERS
#     else:
#         ''' REAL EXPERIMENT '''
#         intervals = [2, 3, 4]
#         nr_intervals_block = 4  # DO NOT CHANGE IT
#         '''
#         # IMPORTANT: if you uPse the block force condition, the numbers of blocks must be even number,
#         # and half of the tot nr that you want
#         # IMPORTANT: if you use the block force condition, the nr_intervals_block must be the double
#         # of the number that you want
#         '''
#         nr_blocks = 3  # ONLY ODD NUMBER
#
#     if n == 0:
#         ''' PRACTICE '''
#         intervals_pool = np.full((1, nr_intervals_block), intervals[0])
#         intervals_pool = np.repeat(intervals_pool, nr_blocks, axis=0)
#         rng = np.random.default_rng()
#         intervals_pool_PR = rng.permuted(intervals_pool, axis=1)
#         Pre_stim_ITI_PR = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool_PR.shape[1])
#         Pre_stim_ITI_PR = np.reshape(Pre_stim_ITI_PR, (nr_blocks, intervals_pool_PR.shape[1]))
#     else:
#         ''' REAL EXPERIMENT '''
#         intervals_pool = np.full((nr_intervals_block * len(intervals)), np.repeat(intervals, nr_intervals_block))
#         intervals_pool = np.array(intervals_pool)
#         force_pool = np.full(((nr_intervals_block+len(force_level))*len(force_level)), force_level*(nr_intervals_block + len(force_level)))
#         intervals_pool_exp = []
#         force_pool_exp = []
#         for i in range(nr_blocks):
#             perm = np.random.permutation(len(intervals_pool))
#             intervals_pool = intervals_pool[perm]
#             intervals_pool_exp.append(intervals_pool)
#             force_pool = force_pool[perm]
#             force_pool_exp.append(force_pool)
#         intervals_pool_exp = np.array(intervals_pool_exp)
#         force_pool_exp = np.array(force_pool_exp)
#         Pre_stim_ITI = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool_exp.shape[1])
#         Pre_stim_ITI = np.reshape(Pre_stim_ITI, (nr_blocks, intervals_pool_exp.shape[1]))



# Plot the results
# plt.figure()
# plt.hist(Pre_stim_ITI_PR, bins=100)
# plt.figure()
# plt.hist(Pre_stim_ITI, bins=100)
# plt.figure()
# plt.hist(force_pool, bins=100)
# plt.show()


# for n in range(2):
#     if n == 0:
#         ''' PRACTICE '''
#         foreperiods = [2.5]
#         nr_foreperiods_block = 6  # DO NOT CHANGE IT
#         nr_blocks = 3  # ONLY ODD NUMBERS
#     else:
#         ''' REAL EXPERIMENT '''
#         foreperiods = [2, 3, 4]
#         nr_foreperiods_block = 1  # DO NOT CHANGE IT
#         '''
#         # IMPORTANT: if you uPse the block force condition, the numbers of blocks must be even number,
#         # and half of the tot nr that you want
#         # IMPORTANT: if you use the block force condition, the nr_foreperiods_block must be the double
#         # of the number that you want
#         '''
#         nr_blocks = 3  # ONLY ODD NUMBER
#
#     if n == 0:
#         ''' PRACTICE '''
#         intervals_pool = np.full((1, nr_foreperiods_block), foreperiods[0])
#         intervals_pool = np.repeat(intervals_pool, nr_blocks, axis=0)
#         rng = np.random.default_rng()
#         intervals_pool_PR = rng.permuted(intervals_pool, axis=1)
#         force_pool_1 = np.full((nr_blocks // len(force_level), intervals_pool.shape[1]),
#                                force_level[0])
#         force_pool_2 = np.full((nr_blocks // len(force_level), intervals_pool.shape[1]),
#                                force_level[1])
#         force_pool_3 = np.full((nr_blocks // len(force_level), intervals_pool.shape[1]),
#                                force_level[2])
#         force_pool_PR = np.vstack((force_pool_1, force_pool_2, force_pool_3))
#         Pre_stim_ITI_PR = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool_PR.shape[1])
#         Pre_stim_ITI_PR = np.reshape(Pre_stim_ITI_PR, (nr_blocks, intervals_pool_PR.shape[1]))
#
#     else:
#         ''' REAL EXPERIMENT '''
#         foreperiod_pool_1 = np.full((1, nr_foreperiods_block), foreperiods[0])
#         foreperiod_pool_2 = np.full((1, nr_foreperiods_block), foreperiods[1])
#         foreperiod_pool_3 = np.full((1, nr_foreperiods_block), foreperiods[2])
#         intervals_pool = np.hstack((foreperiod_pool_1, foreperiod_pool_2, foreperiod_pool_3))
#         intervals_pool = np.repeat(intervals_pool, nr_blocks, axis=0)
#         rng = np.random.default_rng()
#         intervals_pool = rng.permuted(intervals_pool, axis=1)
#         force_pool_1 = np.full((nr_blocks // len(force_level), intervals_pool.shape[1]),
#                                force_level[0])
#         force_pool_2 = np.full((nr_blocks // len(force_level), intervals_pool.shape[1]),
#                                force_level[1])
#         force_pool_3 = np.full((nr_blocks // len(force_level), intervals_pool.shape[1]),
#                                force_level[2])
#         force_pool = np.vstack((force_pool_1, force_pool_2, force_pool_3))
#         np.random.shuffle(force_pool)
#         Pre_stim_ITI = np.random.uniform(jit_low, jit_high, nr_blocks * intervals_pool.shape[1])
#         Pre_stim_ITI = np.reshape(Pre_stim_ITI, (nr_blocks, intervals_pool.shape[1]))








