import pyxdf
import matplotlib.pyplot as plt
import numpy as np

University = 0
if University == 1:
    Path = 'lorenzog'
else:
    Path = 'loren'

Xdf_path = r'c:\Users\\' + Path + '\Documents\PYTHON\ButtonVsSensor\Data_Display2\XDF_FILES\\'
Csv_path = r'c:\Users\\' + Path + '\Documents\PYTHON\ButtonVsSensor\Data_Display2\CSV\\'
Name_data = 'Pilot_7'

data, header = pyxdf.load_xdf(Xdf_path + Name_data + '_ses.xdf')

# Check the data
data[0]


for stream in data:
    y = stream['time_series']

    if isinstance(y, list):
        # list of strings, draw one vertical line for each marker
        for timestamp, marker in zip(stream['time_stamps'], y):
         #   plt.axvline(x=timestamp)
            print(f'Marker "{marker[0]}" @ {timestamp:.2f}s')
    elif isinstance(y, np.ndarray):
        # numeric data, draw as lines
        plt.plot(stream['time_stamps'], y)
    else:
        raise RuntimeError('Unknown stream format')

plt.show()