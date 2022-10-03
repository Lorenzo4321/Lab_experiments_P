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
from multiprocessing import Manager, Process

sample_rate = 520

# Defining stream info:
info_force = pylsl.stream_info('Force_1', 'EEG', 1, sample_rate, 'double64', '01A04310')
force_outlet = pylsl.stream_outlet(info_force)

t_end = time.time() + 10
# sample_count = 0
data1 = []
data2 = []
print("now sending data...")
with nidaqmx.Task() as task:
    # task.add_global_channels("Dev1/ai0", "Dev1/ai0")
    task.ai_channels.add_ai_voltage_chan("Dev1/ai0:1", terminal_config=TerminalConfiguration.RSE)
    task.timing.cfg_samp_clk_timing(rate=sample_rate, sample_mode=constants.AcquisitionType.CONTINUOUS)
    while time.time() < t_end:
        sample = pylsl.vectorf([task.read()[0]])
        sample2 = pylsl.vectorf([task.read()[1]])
        data1.append(sample)
        data2.append(sample2)

print(data1)
print(data2)

# def Ni_data_covllection_2(between_process_force_list2):
#     # Defining stream info:
    # info_force2 = pylsl.stream_info('Force_2', 'EEG', 1, sample_rate, 'double64', '01A04310')
    # force_outlet2 = pylsl.stream_outlet(info_force2)
#     # between_process_force_list2 = []
#     with nidaqmx.Task() as task2:
#         task2.ai_channels.add_ai_voltage_chan("Dev1/ai1", terminal_config=TerminalConfiguration.RSE)
#         task2.timing.cfg_samp_clk_timing(rate=sample_rate, sample_mode=constants.AcquisitionType.CONTINUOUS)
#         while True:
#             between_process_force_list2.append(task2.read())
#             # sample = pylsl.vectorf([task2.read()])
#             # timestamps = pylsl.local_clock()
#             # force_outlet2.push_sample(sample, timestamps)


# if __name__ == '__main__':
    # between_process_force_list = Manager().list()
    # # Ni_collect_process = multiprocessing.Process(name='Ni_collect_process', target=Ni_data_collection, args=(between_process_force_list,))
    # # Ni_collect_process2 = multiprocessing.Process(name='Ni_collect_process2', target=Ni_data_collection_2, args=(between_process_force_list2,))
    # # Ni_collect_process = multiprocessing.Process(name='Ni_collect_process', target=Ni_data_collection)
    # # Ni_collect_process2 = multiprocessing.Process(name='Ni_collect_process2', target=Ni_data_collection_2)
    # # Ni_collect_process.start()
    # # Ni_collect_process2.start()
    # p1 = Process(target=Ni_data_collection, args=(between_process_force_list,between_process_force_list))
    # # p2 = Process(target=Ni_data_collection_2)
    # p1.start()
    # # p2.start()
    # p1.join()
    # # p2.join()



# def trigger_request_process_and_return_response(rows_to_request):
#     process_manager = Manager()
#     shared_queue = process_manager.Queue()
#     shared_queue_list = []
#     list_process = []




    # with nidaqmx.Task() as task1, nidaqmx.Task() as task2:
    #     nidaqmx.Task.add_global_channels("Dev1/ai0", "Dev1/ai0")
    #     task1.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
    #     task1.timing.cfg_samp_clk_timing(rate=sample_rate, sample_mode=constants.AcquisitionType.CONTINUOUS)
    #     task2.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
    #     task2.timing.cfg_samp_clk_timing(rate=sample_rate, sample_mode=constants.AcquisitionType.CONTINUOUS)
    #     while True:
    #         between_process_force_list1.append(task1.read())
    #         between_process_force_list2.append(task2.read())
    #
    #         sample = pylsl.vectorf([task1.read()])
    #         timestamps = pylsl.local_clock()
    #         force_outlet1.push_sample(sample, timestamps)
    #         sample = pylsl.vectorf([task2.read()])
    #         timestamps = pylsl.local_clock()
    #         force_outlet2.push_sample(sample, timestamps)
    #         print(sample)
