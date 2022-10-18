import numpy as np

# Generation of the trial pools
# force_pool = []
# force_pool_PR = []
# foreperiods_pool_PR = []
# Pre_stim_ITI = []
# foreperiods_pool = []
# nr_blocks = []
# Pre_stim_ITI_PR = []


force_level = [0, 1]

class pool:
    def __init__(self, force_pool_PR, Pre_stim_ITI_PR, Pre_stim_ITI, force_pool):
        self.force_pool_PR = force_pool_PR
        self.Pre_stim_ITI_PR = Pre_stim_ITI_PR
        self.Pre_stim_ITI = Pre_stim_ITI
        self.force_pool = force_pool

    def exp(self):

        # global force_pool_PR, Pre_stim_ITI_PR, Pre_stim_ITI, foreperiods_pool_PR, foreperiods_pool
        for n in range(2):
            if n == 0:
                ## PRACTICE ##
                foreperiods = [2.5]
                nr_foreperiods_block = 1  # DO NOT CHANGE IT
                nr_blocks = 2  # ONLY ODD NUMBERS
            else:
                ## REAL EXPERIMENT ##
                foreperiods = [2, 3, 4]
                nr_foreperiods_block = 4  # DO NOT CHANGE IT
                # IMPORTANT: if you use the block force condition, the numbers of blocks must be even number,
                # and half of the tot nr that you want
                # IMPORTANT: if you use the block force condition, the nr_foreperiods_block must be
                # the double of the number that you want
                nr_blocks = 14  # ONLY ODD NUMBERS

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

        # return force_pool_PR, Pre_stim_ITI_PR, Pre_stim_ITI, foreperiods_pool ,foreperiods_pool_PR

    def test(self):
        return "Hello!"

    nr_MVC = 3
    MVC_window = 5
    MVC_threshold = 0.5  # what is the limited force to be considered a press

    def mvc_pool(self):

        for n in range(nr_MVC):
            foreperiods = [2, 3, 4]
            nr_foreperiods_block = 4  # DO NOT CHANGE IT
            nr_blocks = 14  # ONLY ODD NUMBERS


