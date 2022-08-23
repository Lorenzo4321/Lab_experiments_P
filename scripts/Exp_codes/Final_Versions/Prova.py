import numpy as np

force_level = [0, 0.827724271499999]
###### REAL EXPERIMENT #######
foreperiods = [2, 3, 4]
nr_foreperiods_block = 4
nr_blocks = 14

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
Pre_stim_ITI_PR = np.full((nr_blocks, foreperiods_pool_PR.shape[1]), 1.5)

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
