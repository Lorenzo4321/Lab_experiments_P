import nidaqmx
from nidaqmx import constants
from nidaqmx.constants import TerminalConfiguration
from nidaqmx.stream_readers import AnalogMultiChannelReader
import pylsl
from pylsl import stream_outlet
import pandas as pd
import time
import numpy as np

# Defining force stream info:
name = 'Force'
ID = '01A04310'
channels = 1
sample_rate = 150
datatype = 'float32'
streamType = 'EEG'

# streams = resolve_stream('type', 'EEG')
info_force = pylsl.stream_info(name, streamType, channels,  sample_rate, datatype, ID)
force_outlet = pylsl.stream_outlet(info_force)
#force_inlet = pylsl.StreamInlet(info_force)

t_end = time.time() + 1
sample_count = 0

#with nidaqmx.Task() as task:
#    task.ai_channels.add_ai_voltage_chan("Dev1/ai0")
#    task.read(number_of_samples_per_channel=2)

# terminal_config=TerminalConfiguration.RSE
with nidaqmx.Task() as task:
    task.ai_channels.add_ai_voltage_chan("Dev1/ai0")
    task.read(number_of_samples_per_channel=1)
    # print("looking for an EEG stream...")

    print("now sending data...")
    while time.time() < t_end:
        sample = pylsl.vectorf([task.read()])
        # sample, timestamp = force_inlet.pull_sample()
        sample_count += 1
        # chunk, timestamps = force_outlet.push_chunk(sample)   # inlet.pull_chunk()
        # print(pd.Timestamp.now())
        print(sample)
        # task.close()

print(sample_count)

