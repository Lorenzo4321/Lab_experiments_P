
import pprint
import nidaqmx
from nidaqmx.constants import AcquisitionType, TaskMode
from nidaqmx import constants
from nidaqmx.constants import TerminalConfiguration, READ_ALL_AVAILABLE
from nidaqmx import stream_writers, stream_readers

pp = pprint.PrettyPrinter(indent=4)

sample_rate = 520

with nidaqmx.Task() as master_task, nidaqmx.Task() as slave_task:

    master_task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
    master_task.timing.cfg_samp_clk_timing(rate=sample_rate, sample_mode=constants.AcquisitionType.CONTINUOUS)

    slave_task.ai_channels.add_ai_voltage_chan("Dev1/ai1", terminal_config=TerminalConfiguration.RSE)
    slave_task.timing.cfg_samp_clk_timing(rate=sample_rate, sample_mode=constants.AcquisitionType.CONTINUOUS)

    master_task.control(TaskMode.TASK_COMMIT)


    print('2 Channels 1 Sample Read Loop 10: ')
    slave_task.start()
    master_task.start()

    for _ in range(10):
        master_data = master_task.read(number_of_samples_per_channel=10)
        slave_data = slave_task.read(number_of_samples_per_channel=10)

        print('Master Task Data: ')
        pp.pprint(master_data)
        print('Slave Task Data: ')
        pp.pprint(slave_data)