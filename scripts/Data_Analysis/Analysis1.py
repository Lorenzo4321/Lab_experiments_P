import mne
from mne.datasets import misc
import numpy as np
import pyxdf
from matplotlib import pyplot as plt
import sys

University = 1
if University == 1:
    user = 'lorenzog'
else:
    user = 'loren'

Exp_PC = False
Exp = 'data'
Name_data = 'Prova_EMG6_eeg'
Folder = 'Test'

misc.data_path()


if University == 1 and Exp_PC is False:
    Xdf_path = 'c:/Users/' + user + '/Documents/PYTHON/Dataset/' + Folder + '/'
    print(Xdf_path)
    # Csv_path = r'c:\Users\lorenzog\Documents\PYTHON\HBFS_Analysis_P\data\Data_Display2\CSV\\'
elif University == 0 and Exp_PC is False:
    Xdf_path = ''
    # Csv_path = r'c:\Users\loren\Documents\PYTHON\Force_Experiments_P\data\Data_Display2\\'+ Exp +'\CSV\\'
else:
    Xdf_path = ""
    # Csv_path = r'c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2\\'+ Exp +'\CSV\\'


streams, header = pyxdf.load_xdf(Xdf_path + Name_data + '.xdf')

data_eeg = streams[0]['time_series'][69:70]

data_eeg

assert data_eeg.shape[0] == 5  # four raw EEG plus one stim channel
data_eeg[:4:2] -= data_eeg[1:4:2]  # subtract (rereference) to get two bipolar EEG
data = data_eeg[::2]  # subselect
data[:2] *= (1e-6 / 50 / 2)  # uV -> V and preamp gain
sfreq = float(streams[0]["info"]["nominal_srate"][0])
info = mne.create_info(3, sfreq, ["eeg", "eeg", "stim"])
raw = mne.io.RawArray(data, info)
raw.plot(scalings=dict(eeg=100e-6), duration=1, start=14)


assert data.shape[0] == 5  # four raw EEG plus one stim channel
data[:4:2] -= data[1:4:2]  # subtract (rereference) to get two bipolar EEG



# Check the data
x = data[2]['time_stamps']
y = data[2]['time_series']
plt.plot(x, y)
plt.show()
