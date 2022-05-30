import nidaqmx
from nidaqmx.constants import TerminalConfiguration
import pylsl
from pylsl import stream_outlet
import pandas as pd
import time

'''
Acquisition of the NI card signal
:param between_proccess_force_list:
:return:
'''

# Defining force stream info:
name = 'Force'
ID = '01A04310'
channels = 1
sample_rate = 100
datatype = 'float32'
streamType = 'EEG'

# streams = resolve_stream('type', 'EEG')
info_force = pylsl.stream_info(name, streamType, channels,  sample_rate, datatype, ID)
# force_outlet = pylsl.stream_outlet(info_force)
force_inlet = pylsl.StreamInlet(info_force[0])

t_end = time.time() + 7
sample_count = 0

with nidaqmx.Task() as task:
    task.ai_channels.add_ai_voltage_chan("Dev1/ai0",  terminal_config=TerminalConfiguration.RSE)
    # print("looking for an EEG stream...")

    print("now sending data...")
    while time.time() < t_end:
        sample = pylsl.vectorf([task.read()])
        sample_count += 1
        # chunk, timestamps = force_outlet.push_chunk(sample)   # inlet.pull_chunk()
        # print(pd.Timestamp.now())
        print(sample)
        # task.close()

print(sample_count)

if __name__ == '__main__':
    main()


'''
    # Defining markers stream info:
    name_stream = 'My_Markers'
    ID = '1367D1'
    channels = 1
    sample_rate = 0
    datatype = 'string'
    streamType = 'Markers'

    trigg_info = pylsl.stream_info(name_stream, streamType, channels, sample_rate, datatype, ID)
    trigg_outlet = pylsl.stream_outlet(trigg_info)
'''