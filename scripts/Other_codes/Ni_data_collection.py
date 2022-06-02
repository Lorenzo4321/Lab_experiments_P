import nidaqmx
from nidaqmx import constants
from nidaqmx.constants import TerminalConfiguration, READ_ALL_AVAILABLE
from nidaqmx import stream_writers, stream_readers
import pylsl
from pylsl import stream_outlet
import pandas as pd
import time
import numpy as np
import multiprocessing
from multiprocessing import Manager

# Defining force stream info:
name = 'Force'
ID = '01A04310'
channels = 1
sample_rate = 150
fs_acq = 100
datatype = 'double64' #'cf_float32', 'cf_double64', 'cf_string', 'cf_int32', 'cf_int16','cf_int8
streamType = 'EEG'

# streams = resolve_stream('type', 'EEG')
info_force = pylsl.stream_info(name, streamType, channels,  sample_rate, datatype, ID)
force_outlet = pylsl.stream_outlet(info_force)
#force_inlet = pylsl.StreamInlet(info_force)

t_end = time.time() + 1
# sample_count = 0
data = []
# terminal_config=TerminalConfiguration.RSE
def Ni_data_collection(between_process_force_list):
        with nidaqmx.Task() as task:
            task.ai_channels.add_ai_voltage_chan("Dev1/ai0")
            #task.read(number_of_samples_per_channel=1)
            # print("looking for an EEG stream...")
            #DAQmxGetReadAttribute()
            task.timing.cfg_samp_clk_timing(rate=fs_acq, sample_mode=constants.AcquisitionType.CONTINUOUS)

            print("now sending data...")
            while time.time() < t_end:
                sample = pylsl.vectorf([task.read()])
                between_process_force_list.append(sample)   # number_of_samples_per_channel=4
                data.append(sample)
                # sample, timestamp = force_inlet.pull_sample()
                # sample_count += 1
                # chunk, timestamps = force_outlet.push_chunk(sample)   # inlet.pull_chunk()
                # print(pd.Timestamp.now())
                # reader = stream_readers.AnalogMultiChannelReader(task.in_stream)
                # writer = stream_writers.AnalogMultiChannelWriter(task.out_stream)
                print(sample)
                # task.close()

if __name__ == '__main__':
    mgr = Manager()
    force_list = mgr.list()
    Ni_collect_process = multiprocessing.Process(target=Ni_data_collection, args=(between_process_force_list,))

 #   print(Ni_data_collection(between_process_force_list))
    print(force_list)
