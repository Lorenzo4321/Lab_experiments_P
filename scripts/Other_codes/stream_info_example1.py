import nidaqmx.system
import time
import pylsl
from nidaqmx.constants import TerminalConfiguration
import matplotlib.pyplot as plt
import multiprocessing

timest = 0
plot = False

# Defining force stream info:
name = 'Force'
ID = 'Force'
channels = 1
sample_rate = 700
datatype = 'float32'
streamType = 'EEG'

info_force = pylsl.stream_info(name, streamType, channels, sample_rate, datatype, ID)  # 'float32'

# Defining markers stream info:
name = 'My_Markers'
ID = '1367DD'
channels = 1
sample_rate = 1000
datatype = 'string'
streamType = 'Markers'

trigg_info = pylsl.stream_info(name, streamType, channels, sample_rate, datatype, ID)
trigg_outlet = pylsl.stream_outlet(trigg_info)



# next make an outlet
outlet = None
outlet = pylsl.stream_outlet(info_force)

if plot == True:
    # plt.ion()
    plt.axis([0, 1, 0, 1])

Time_0 = time.time()
Time_1 = Time_0 + 0.5
# def Ni_data_collection():

with nidaqmx.Task() as task:
    task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)
    task.channel_names
    #    print("now sending data...")
    while True:
    #   between_proccess_force_list.append(task.read())
       stamp = time.time()  # 100 #local_clock()-0.125
       sample = pylsl.vectorf([task.read()])
       outlet.push_sample(sample, stamp)

       if timest == 1:
            print(stamp[0])
       else:
            print(sample[0])

       if plot == True:
            plt.plot(stamp, sample)
            plt.pause(0.001)

       if stamp > Time_1:
            break

    task.is_task_done()
  #  task.close()






# mgr = multiprocessing.Manager()
# between_process_force_list = multiprocessing.Manager().list()
# Ni_collect_process = multiprocessing.Process(target=Ni_data_collection, args=(between_process_force_list,))

# Ni_data_collection()




'''
Acquisition of the NI card signal
:param between_proccess_force_list:
:return:


# Defining stream info:
name = 'Force'
ID = '01A04310'
channels = 1
sample_rate = 1000
datatype = 'float32'
streamType = 'EEG'

info_force = pylsl.stream_info(name, streamType, channels, sample_rate, datatype, ID)
outlet = pylsl.stream_outlet(info_force)

with nidaqmx.Task() as task:
    task.ai_channels.add_ai_voltage_chan("Dev1/ai0", terminal_config=TerminalConfiguration.RSE)

    while True:
        between_proccess_force_list.append(task.read())
        sample = pylsl.vectorf([task.read()])
        #      outlet.push_sample(sample)
        outlet.push_chunk(sample)
'''


'''
import matplotlib.pyplot as plt

plt.ion()
for i in range(100):
    x = range(i)
    y = range(i)
    # plt.gca().cla() # optionally clear axes
    plt.plot(x, y)
    plt.title(str(i))
    plt.draw()
    plt.pause(0.1)

plt.show(block=True) # block=True lets the window stay open at the end of the animation.
'''


