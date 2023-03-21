import multiprocessing
import pylsl
import pygame
import sounddevice as sd
from scipy.io import wavfile
import numpy as np
import multiprocessing
import nidaqmx
from nidaqmx.constants import TerminalConfiguration, AcquisitionType
import time
from pylsl import StreamInfo, StreamOutlet, local_clock

pygame.init()
infoObject = pygame.display.Info()
WIDTH, HEIGHT = infoObject.current_w, infoObject.current_h
size = WIDTH-400, HEIGHT-400
BLACK = [0,0,0]
WHITE = [255,255,255]
GREY = [128, 128, 128]
GREEN = [127, 255, 0]
RED = [255,127,0]

## 30 m.sec audio. could be delivered to left or right tactor.
audio_path = "C:\\Users\\owner\\Documents\\"
left = 'L.wav'
right = 'R.wav'

## determines which tactor to send stimulus to
left_trig = True

if left_trig:
    audio_path = audio_path + left
else:
    audio_path = audio_path + right

device_index = -1

## load audio file
rate, data = wavfile.read(audio_path)
sound_data = data
sound_data[:,1] = 1500


# left = False
# if left == True:
#     sound_data[:,1] = sound_data[:,0]
#     sound_data[:,0] = 0

# print('before: ', sound_data)
# sound_data[:,1] = sound_data[:,0]
# sound_data[:,0] = 3000
# print('after: ', sound_data)

def query_devices():
    '''
    find the 'boreas' soundcard output with minimal latency.
    :return:
    '''
    global device_index
    device_list = sd.query_devices()
    for i in range(len(device_list)):
        if 'Boreas' in device_list[i]['name'] and device_list[i]['default_low_input_latency'] < 0.004:
            device_index = i
            break
    sd.default.latency = 'low'
    print(device_index)



class Experiment(object):

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(size)
        self.font = pygame.font.SysFont("david", 30)
        self.total_flag = True



    def display_text(self, text_str='', text_str_2='', text_str_3='', text_str_4='', text_str_5='', refresh=True, color=WHITE):
        '''
        displays a text on screen using pygame screen
        :param text_str: text
        :param text_str_2: text
        :param text_str_3: text
        :param text_str_4: text
        :param text_str_5: text
        :param refresh: whether to restart the screen before adding extra text. default = True
        :param color: text color
        :return:
        '''
        if refresh == True:
            self.screen.fill(BLACK)
            pygame.display.flip()

        text = self.font.render(text_str, True, color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_2, True, color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 40
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_3, True, color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 80
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_4, True, color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 120
        self.screen.blit(text, textrect)

        text = self.font.render(text_str_5, True, color)
        textrect = text.get_rect()
        textrect.centerx = self.screen.get_rect().centerx
        textrect.centery = self.screen.get_rect().centery + 200
        self.screen.blit(text, textrect)

        pygame.display.flip()

    def send_tactile(self):
        '''
        play sound file through given device and send marker to LSL.
        :return:
        '''

        markers_outlet.push_sample(['stim_start'])
        triggered.value = 7
        sd.play(sound_data, rate, device=device_index, mapping=[1, 2])
        triggered.value = 0



    def wait_for_press(self):
        '''
        Wait until a key is pressed.
        iterates through the events of pygame looking for a key press.
        if the key press is of SPACE breaks code and sends trigger.
        if the key press is of ESC exits code
        '''
        pygame.event.clear()
        continue_flag = True
        while continue_flag:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        continue_flag = False
                        pygame.event.clear()
                        print(1)
                        break


                    if event.key == pygame.K_ESCAPE:
                        pygame.display.quit()
                        pygame.quit()
                        self.total_flag = False
                        Ni_collect_process.terminate()
                        exit()
                        quit()
                pygame.event.clear()



    def one_stim_one_press(self):
        ex.display_text(text_str='press SPACE to start')
        while self.total_flag == True:
            pygame.event.clear()
            ex.wait_for_press()
            self.send_tactile()


    def several_stim_one_press(self, ISI, stim_num):
        while self.total_flag == True:
            ex.display_text(text_str='press SPACE to start', text_str_2=(str(stim_num) + ' stim for every press'))
            pygame.event.clear()
            self.wait_for_press()
            ex.display_text(text_str='delivering stimlui', color=GREEN)
            for i in range(stim_num):
                self.send_tactile()
                pygame.time.wait(ISI)




def Ni_data_collection(between_process_list):
    """
    A function to be used as a sub-process.
    Continously feeds an LSL stream with data drawn from the NI card.
    :return:
    """
    sample_rate = 1024/2
    # Defining stream info:
    info_force = pylsl.stream_info('NI', 'EEG', 1, sample_rate, 'float32', '01A04310')
    force_outlet = pylsl.stream_outlet(info_force)
    info_marker = pylsl.stream_info('Manual_Marker_Stream', 'EEG', 1, sample_rate, 'float32', '01A04310')
    manual_marker_stream = pylsl.stream_outlet(info_marker)

    with nidaqmx.Task() as task:
        task.ai_channels.add_ai_voltage_chan("Dev1/ai2", terminal_config=TerminalConfiguration.RSE)
        task.timing.cfg_samp_clk_timing(sample_rate, sample_mode=AcquisitionType.CONTINUOUS,
                                        samps_per_chan=10)
        while True:
            sample = pylsl.vectorf([task.read()])
            force_outlet.push_sample(sample)
            manual_marker_stream.push_sample(pylsl.vectorf([between_process_list[-1]]))

def Ni_data_collection2(between_process_list):
    """
    A function to be used as a sub-process.
    Continously feeds an LSL stream with data drawn from the NI card.
    :return:
    '01A04310'
    'myuid34234'
    """
    srate = 512
    NI_srate = srate
    # Defining stream info:
    info_force = pylsl.stream_info('NI', 'EEG', 1, srate, 'float32', 'myuid34234')
    force_outlet = pylsl.stream_outlet(info_force)
    info_marker = pylsl.stream_info('Manual_Marker_Stream', 'EEG', 1, srate, 'float32', 'myuid34234')
    manual_marker_stream = pylsl.stream_outlet(info_marker)

    with nidaqmx.Task() as task:
        task.ai_channels.add_ai_voltage_chan("Dev1/ai2", terminal_config=TerminalConfiguration.RSE)
        task.timing.cfg_samp_clk_timing(NI_srate, sample_mode=AcquisitionType.CONTINUOUS,
                                        samps_per_chan=10)
        start_time = pylsl.local_clock()
        sent_samples = 0
        while True:
            elapsed_time = pylsl.local_clock() - start_time
            required_samples = int(srate * elapsed_time) - sent_samples
            for sample_ix in range(required_samples):
                # make a new random n_channels sample; this is converted into a
                # pylsl.vectorf (the data type that is expected by push_sample)
                mysample = [task.read()]
                print(task.read())
                mysample_marker = [triggered.value]
                # now send it
                force_outlet.push_sample(mysample)
                manual_marker_stream.push_sample(mysample_marker)
            sent_samples += required_samples
            # now send it and wait for a bit before trying again.

def Ni_data_collection3(triggered):
    """
    A function to be used as a sub-process.
    Continously feeds an LSL stream with data drawn from the NI card.
    :return:
    '01A04310'
    'myuid34234'
    """
    srate = 512
    # Defining stream info:
    info_NI = pylsl.stream_info('NI', 'EEG', 1, srate, 'float32', 'myuid34234')
    NI_outlet = pylsl.stream_outlet(info_NI)
    info_marker = pylsl.stream_info('Manual_Marker_Stream', 'EEG', 1, srate, 'float32', 'myuid34234')
    manual_marker_stream = pylsl.stream_outlet(info_marker)

    with nidaqmx.Task() as task:
        task.ai_channels.add_ai_voltage_chan("Dev1/ai2", terminal_config=TerminalConfiguration.RSE)
        task.timing.cfg_samp_clk_timing(srate, sample_mode=AcquisitionType.CONTINUOUS,
                                        samps_per_chan=10)
        start_time = pylsl.local_clock()
        sent_samples = 0
        NI_buffer = np.zeros((10000, 1), dtype=np.float32)
        markers_buffer = np.zeros((10000, 1), dtype=np.float32)
        while True:
            elapsed_time = pylsl.local_clock() - start_time
            required_samples = int(srate * elapsed_time) - sent_samples
            for sample_ix in range(required_samples):
                # make a new random n_channels sample; this is converted into a
                # pylsl.vectorf (the data type that is expected by push_sample)
                NI_buffer[sample_ix, 0] = task.read()
                markers_buffer[sample_ix, 0] = triggered.value
                # now send it
            NI_outlet.push_chunk(NI_buffer[:required_samples])
            manual_marker_stream.push_chunk(markers_buffer[:required_samples])
            sent_samples += required_samples


# def Ni_data_collection2(between_process_list):
#     """
#     A function to be used as a sub-process.
#     Continously feeds an LSL stream with data drawn from the NI card.
#     :return:
#     """
#     sample_rate = 1024
#     # Defining stream info:
#     info_force = pylsl.stream_info('NI', 'EEG', 1, sample_rate, 'double64', '01A04310')
#     force_outlet = pylsl.stream_outlet(info_force)
#     info_marker = pylsl.stream_info('Manual_Marker_Stream', 'EEG', 1, sample_rate, 'double64', '01A04310')
#     manual_marker_stream = pylsl.stream_outlet(info_marker)
#
#     with nidaqmx.Task() as task:
#         task.ai_channels.add_ai_voltage_chan("Dev1/ai2", terminal_config=TerminalConfiguration.RSE)
#         task.timing.cfg_samp_clk_timing(sample_rate, sample_mode=AcquisitionType.CONTINUOUS,
#                                         samps_per_chan=10)
#         count = 1
#         sample_NI = []
#         sample_marker = []
#         while True:
#             sample_NI.append([task.read()])
#             sample_marker.append(between_process_list[-1])
#             count += 1
#             if count == sample_rate:
#                 force_outlet.push_chunk(np.array(sample_NI, dtype=np.float32))
#                 manual_marker_stream.push_chunk(pylsl.vectorf(sample_marker))
#                 count = 1
#                 sample_NI = [0]
#                 sample_marker = [0]
#




if __name__ == '__main__':

    ## create markers stream
    markers_info = pylsl.stream_info('My_Markers', 'Markers', 1, 0, 'string', '1367D1')
    markers_outlet = pylsl.stream_outlet(markers_info)

    ## create subprocess with a continous loop which acquires data from the NI card and feeds it to the LSL stream
    mgr = multiprocessing.Manager()
    between_process_list = mgr.list()
    between_process_list.append(0)
    triggered = multiprocessing.Value('i', 1)
    Ni_collect_process = multiprocessing.Process(target=Ni_data_collection3, args=(triggered,))
    Ni_collect_process.start()



    query_devices()
    ex = Experiment()
    stim_num = 150
    flag = True

    #ex.one_stim_one_press()
    ex.several_stim_one_press(ISI=2000,stim_num=50)
    Ni_collect_process.terminate()
    exit()
    quit()

