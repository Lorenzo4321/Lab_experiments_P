"""

"""

# __all__ = []

import pylsl
import nidaqmx
from nidaqmx.constants import TerminalConfiguration, AcquisitionType
import multiprocessing
import pandas as pd

# =================
# === Constants ===
# =================

sample_rate = 1024

CSV_df_triggers = pd.DataFrame()
MVC_CSV_triggers = pd.DataFrame()


def ni_data_collection(between_process_force_list):
    """
    Acquisition of the NI card signal
    :param between_process_force_list:
    :return:
    """

    # Defining stream info:
    info_force = pylsl.stream_info('Force', 'EEG', 1, sample_rate, 'double64', '01A04310')
    force_outlet = pylsl.stream_outlet(info_force)

    with nidaqmx.Task() as task:
        task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
        task.timing.cfg_samp_clk_timing(sample_rate, sample_mode=AcquisitionType.CONTINUOUS,
                                        samps_per_chan=10)
        while True:
            between_process_force_list.append(task.read())
            sample = pylsl.vectorf([task.read()])
            timestamps = pylsl.local_clock()
            force_outlet.push_sample(sample, timestamps)


def fake_data(between_process_force_list):
    """
    Fake data instead of NI card collection process.
    Allows to run the code without the NI card.
    Fake_force = int, in voltage.
    :return:
    """

    # Defining stream info:
    info_force = pylsl.stream_info('Force', 'EEG', 1, sample_rate, 'double64', '01A04310')
    # force_outlet = pylsl.stream_outlet(info_force)
    fake_force = 1

    while True:
        between_process_force_list.append(fake_force)


def ni_collect_process(between_process_force_list):
    """
    create a multiprocess, to run the experiment in background
    :return:
    """
    multiprocessing.Process(target=ni_data_collection, args=(between_process_force_list,))

    # Ni_collect_process = multiprocessing.Process(target=fake_data, args=(between_process_force_list,))


def trigg_collection(trigger):
    """
    collect the triggers and send them both in the streams and in the csv file
    :return:
    """
    # import the trigger stream
    trigg_info = pylsl.stream_info('My_Markers', 'Markers', 1, 0, 'string', '1367D1')
    trigg_outlet = pylsl.stream_outlet(trigg_info)
    # push trigger sample in the lsl stream
    trigg_outlet.push_sample([trigger])
    # push trigger sample in the csv file
    # self.CSV_df_triggers.loc[self.total_trial_num, trigger] = pylsl.local_clock()
