
import matplotlib
from matplotlib import pyplot as plt
import sys
import pyxdf
streams, header = pyxdf.load_xdf('r:/Experiments/TIMECODE_WP1p3/Datasets/Force_experiments/TPM/XDF/S08_TM.xdf')

# Check the data
x = streams[2]['time_stamps']
y = streams[2]['time_series']
plt.plot(x, y)
plt.show()

