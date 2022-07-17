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


def Ni_data_collection():
    '''
    Acquisition of the NI card signal
    :param between_process_force_list:
    :return:
    '''

    sample_rate = 520
    # Defining stream info:
    info_force = pylsl.stream_info('Force_1', 'EEG', 1, sample_rate, 'double64', '01A04310')
    force_outlet = pylsl.stream_outlet(info_force)
    between_process_force_list = []

    with nidaqmx.Task() as task:
        task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
        task.timing.cfg_samp_clk_timing(rate=sample_rate, sample_mode=constants.AcquisitionType.CONTINUOUS)
        while True:
            between_process_force_list.append(task.read())
            sample = pylsl.vectorf([task.read()])
            timestamps = pylsl.local_clock()
            force_outlet.push_sample(sample, timestamps)
            print(sample)


def Ni_data_collection_2():
    '''
    Acquisition of the NI card signal
    :param between_process_force_list2:
    :param between_process_force_list:
    :return:
    '''

    sample_rate = 520
    # Defining stream info:
    info_force2 = pylsl.stream_info('Force_2', 'EEG', 1, sample_rate, 'double64', '01A04310')
    force_outlet2 = pylsl.stream_outlet(info_force2)
    between_process_force_list2 = []
    with nidaqmx.Task() as task2:
        task2.ai_channels.add_ai_voltage_chan("Dev1/ai1", terminal_config=TerminalConfiguration.RSE)
        task2.timing.cfg_samp_clk_timing(rate=sample_rate, sample_mode=constants.AcquisitionType.CONTINUOUS)
        while True:
            between_process_force_list2.append(task2.read())
            sample = pylsl.vectorf([task2.read()])
            timestamps = pylsl.local_clock()
            force_outlet2.push_sample(sample, timestamps)

if __name__ == '__main__':
    # mgr = Manager()
    # force_list = mgr.list()
    # Ni_collect_process = multiprocessing.Process(name='Ni_collect_process', target=Ni_data_collection, args=(between_process_force_list,))
    # Ni_collect_process2 = multiprocessing.Process(name='Ni_collect_process2', target=Ni_data_collection_2, args=(between_process_force_list2,))
    Ni_collect_process = multiprocessing.Process(name='Ni_collect_process', target=Ni_data_collection)
    # Ni_collect_process2 = multiprocessing.Process(name='Ni_collect_process2', target=Ni_data_collection_2)
    Ni_collect_process.start()
    # Ni_collect_process2.start()

 #   print(Ni_data_collection(between_process_force_list))

# import multiprocessing
# import time
# def add():
#     while True:
#         print (1)
#         time.sleep(3)
#
# def sud():
#      while True:
#         print(0)
#         time.sleep(3)
# if __name__ == '__main__':
#     p1 = multiprocessing.Process(name='p1', target=add)
#     p = multiprocessing.Process(name='p', target=sud)
#     p1.start()
#     p.start()

# Ni_data_collection(between_process_force_list)
# Ni_data_collection2(between_process_force_list2)

