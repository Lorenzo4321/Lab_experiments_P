import sys
import glob
import serial
import ctypes
import random
import time
import numpy as np
import psychopy

###########################################
# open parallel communication (EEG system) #
###########################################

try:
	import os  # for path manipulating functions
	from ctypes import windll  # for the parallel drivers
	#	path_to_dll_file = os.path.join(exp.get_file('plugins/parallel_port_trigger_init/'), 'inpout32.dll') #the path to the drivers that come with opensesame
	#path_to_dll_file =
	path_to_dll_file = 'c:/Users/Disply2/Documents/Experiments/Lorenzo_Exp/Force_experiments_P/scripts/Exp_codes/Triggers/inpoutx64.dll'
	print(path_to_dll_file)
	global io
	io = windll.LoadLibrary(path_to_dll_file) #loading the driver
	port = 0x378 # usually this port, may change depending on specific computer setup to 0x278 or to different values on non windows OSes
except Exception as e:
	print(e)
	raise Exception('failed to import parallel port driver',e)

def sendTrigger(code):
	try:
		io.DlPortWritePortUchar(port,code)	# activate pins
		time.sleep(0.005)					# wait
		io.DlPortWritePortUchar(port,0)		# deactivate pins
	except Exception as e:
		print(e)
		raise Exception('failed to write to parallel port',e)


sendTrigger(0) # to reset the port to 0 (9 can be sent as verification or changed to 0)










