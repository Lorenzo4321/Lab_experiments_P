# External packages
import random
import numpy as np
import matplotlib.pyplot as plt


# Choose the modality
Fix_cond_block = False
# Parameters
foreperiods = [1]  # Foreperiods possibilities
# foreperiods = [1000, 2000, 3000]
nr_foreperiods_block = 2  # nr trials each block
nr_blocks = 2  # nr blocks (separated by breaks)

foreperiods_pool = np.zeros((nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))
Pre_stim_ITI = np.random.uniform(0.7, 1.3, nr_blocks*len(np.repeat(foreperiods, nr_foreperiods_block)))
Pre_stim_ITI = np.resize(Pre_stim_ITI,(nr_blocks, len(np.repeat(foreperiods, nr_foreperiods_block))))

if Fix_cond_block is True:
    for i in range(nr_blocks):
        # if Fix_cond_block is True:
        random.shuffle(foreperiods)
        foreperiods_pool[i, :] = np.repeat(foreperiods, nr_foreperiods_block)
else:
    for i in range(nr_blocks):
        # if Fix_cond_block is True:
        For_block = np.repeat(foreperiods, nr_foreperiods_block)
        random.shuffle(For_block)
        foreperiods_pool[i, :] = For_block

for Active_Block in range(len(foreperiods_pool)):
    for Active_trial in range(len(foreperiods_pool[0])):
         print(foreperiods_pool[Active_Block, Active_trial])
    if Active_Block == len(foreperiods_pool) - 1:
         print('Finish')
    else:
        print('Break')


## Create random sample before the intervals

s = np.random.uniform(0.7, 1.3, 400)
count, bins, ignored = plt.hist(s, 15, density=True)
plt.plot(bins, np.ones_like(bins), linewidth=2, color='r')
plt.show()






