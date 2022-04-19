import pyxdf
import matplotlib
# matplotlib.use("Qt5Agg")
from matplotlib import pyplot as plt
import sys

#print(sys.getrecursionlimit())
#sys.setrecursionlimit(5000)

University = 1
Exp_PC = True
Exp = 'Up&Down'
Name_data = 'LorenzoUD_1'

if University == 1 & Exp_PC == False:
    Xdf_path = r"c:\Users\lorenzog\Documents\PYTHON\ButtonVsSensor\Data_Display2\XDF_FILES\\"
    Csv_path = r'c:\Users\lorenzog\Documents\PYTHON\ButtonVsSensor\Data_Display2\CSV\\'
elif University == 0 & Exp_PC == False:
    Xdf_path = r'c:\Users\loren\Documents\PYTHON\ButtonVsSensor\Data_Display2\XDF_FILES\\'
    Csv_path = r'c:\Users\loren\Documents\PYTHON\ButtonVsSensor\Data_Display2\CSV\\'
else:
    Xdf_path = r'r:\Experiments\TIMECODE_WP1p3\Force_Experiments_P\data\Data_Display2\\'+ Exp +'\XDF\\'
    Csv_path = r'r:\Experiments\TIMECODE_WP1p3\Force_Experiments_P\data\Data_Display2\\'+ Exp +'\CSV\\'

data, header = pyxdf.load_xdf(Xdf_path + Name_data + '.xdf')

# Check the data
x = data[1]['time_stamps']
y = data[1]['time_series']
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


