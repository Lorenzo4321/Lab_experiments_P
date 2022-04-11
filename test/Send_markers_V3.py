"""Example program to demonstrate how to send string-valued markers into LSL."""

import random
import time
import pylsl

# first create a new stream info (here we set the name to MyMarkerStream,
# the content-type to Markers, 1 channel, irregular sampling rate,
# and string-valued data) The last value would be the locally unique
# identifier for the stream as far as available, e.g.
# program-scriptname-subjectnumber (you could also omit it but interrupted
# connections wouldn't auto-recover). The important part is that the
# content-type is set to 'Markers', because then other programs will know how
#  to interpret the content

### Define markers
# Defining markers stream info:
name_stream = 'My_Markers'
ID = '1367D1'
channels = 1
sample_rate = 0
datatype = 'string'
streamType = 'Markers'

trigg_info = pylsl.stream_outlet(name_stream, streamType, channels, sample_rate, datatype, ID)
# next make an outlet
trigg_outlet = pylsl.stream_outlet(trigg_info, chunk_size=50)


    def SendMark(self):

        # pick a sample to send an wait for a bit
        self.outlet.push_sample([)])


if __name__ == '__main__':
    main()