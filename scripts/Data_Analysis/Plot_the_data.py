import pyxdf
import matplotlib
# matplotlib.use("Qt5Agg")
from matplotlib import pyplot as plt
import sys

University = 0
Exp_PC = False
Exp = 'Tests'
Name_data = 'Steady_Force_1'

if University == 1 & Exp_PC is False:
    Xdf_path = r"c:\Users\lorenzog\Documents\PYTHON\Force_Experiments_P\data\Data_Display2\XDF_FILES\\"
    Csv_path = r'c:\Users\lorenzog\Documents\PYTHON\Force_Experiments_P\data\Data_Display2\CSV\\'
elif University == 0 & Exp_PC is False:
    Xdf_path = r'c:\Users\loren\Documents\PYTHON\Force_Experiments_P\data\Data_Display2\\'+ Exp +'\XDF\\'
    Csv_path = r'c:\Users\loren\Documents\PYTHON\Force_Experiments_P\data\Data_Display2\\'+ Exp +'\CSV\\'
else:
    #Xdf_path = r'r:\Experiments\TIMECODE_WP1p3\Force_Experiments_P\data\Data_Display2\\'+ Exp +'\XDF\\'
    #Csv_path = r'r:\Experiments\TIMECODE_WP1p3\Force_Experiments_P\data\Data_Display2\\'+ Exp +'\CSV\\'
    Xdf_path = r'c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2\\'+ Exp +'\XDF\\'
    Csv_path = r'c:\Users\Disply2\Documents\Experiments\Lorenzo_Exp\Force_experiments_P\data\Data_Display2\\'+ Exp +'\CSV\\'

data, header = pyxdf.load_xdf(Xdf_path + Name_data + '.xdf')

# Check the data
x = data[0]['time_stamps']
y = data[0]['time_series']
plt.plot(x, y)
plt.show()

#x = data[0]['time_stamps']
#y = data[0]['time_series']
#plt.plot(x, y)
#plt.show()
##
'''
for stream in data:
    y = stream['time_series']
    if isinstance(y, list):
        # list of strings, draw one vertical line for each marker
        for timestamp, marker in zip(stream['time_stamps'], y):
           # print(f'Marker "{marker[0]}" @ {timestamp:.2f}s')
           plt.plot(stream['time_stamps'], np.full_like(stream['time_stamps'], 1), 'ro')
    elif isinstance(y, np.ndarray):
        # numeric data, draw as lines
        plt.plot(stream['time_stamps'], y)
    else:
        raise RuntimeError('Unknown stream format')
'''


