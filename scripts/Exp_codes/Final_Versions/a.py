---
API: 2.1
OpenSesame: 3.3
.11
Platform: nt
---
set width 1024
set
uniform_coordinates
yes
set
title
"Double flash illusion task - audio and touch"
set
subject_parity
even
set
subject_nr
0
set
start
experiment
set
sound_sample_size - 16
set
sound_freq
48000
set
sound_channels
2
set
sound_buf_size
1024
set
sampler_backend
psycho
set
round_decimals
2
set
mouse_backend
psycho
set
keyboard_backend
psycho
set
height
768
set
fullscreen
no
set
form_clicks
no
set
foreground
white
set
font_underline
no
set
font_size
18
set
font_italic
no
set
font_family
mono
set
font_bold
no
set
experiment_path
"\\\\132.64.189.200\\DataAyelet\\Experiments\\Aud_Vis_Tac_DubleFlash\\task"
set
disable_garbage_collection
yes
set
description
"The main experiment item"
set
coordinates
uniform
set
compensation
0
set
color_backend
psycho
set
clock_backend
psycho
set
canvas_backend
psycho
set
background
black

define
inline_script
DefineStimParam
set
description
"Executes Python code"
___run__
var.stimDur = 12  # Stimulus duration in ms
__end__
set
_prepare
""

define
inline_script
Print
set
description
"Executes Python code"
___run__
print('SOA ={}'.format(var.SOA))
# print('delay ={}'.format(var.time_bip2 - var.time_bip1 - var.SOA - var.stimDur))
__end__
set
_prepare
""

define
advanced_delay
SOA_interval
set
jitter_mode
Uniform
set
jitter
0
set
duration
"[SOA]"
set
description
"Waits for a specified duration"

define
inline_script
Since_to_freshRate
set
description
"Executes Python code"
set
_run
""
set
_prepare
""

define
sketchpad
bad
set
duration
500
set
description
"Displays stimuli"
draw
textline
center = 1
color = white
font_bold = no
font_family = mono
font_italic = no
font_size = 30
html = yes
show_if = always
text = "WRONG!<br />+<br />"
x = 0
y = 0
z_index = 0

define
synth
beep1
set
volume
1
set
pan
0
set
osc
sine
set
length
7
set
freq
3500
set
duration
sound
set
description
"A basic sound synthesizer"
set
decay
1
set
attack
1

define
synth
beep2
set
volume
1
set
pan
0
set
osc
sine
set
length
7
set
freq
500
set
duration
sound
set
description
"A basic sound synthesizer"
set
decay
0
set
attack
0

define
sketchpad
break
set
duration
0
set
description
"Displays stimuli"
draw
textline
center = 1
color = white
font_bold = no
font_family = mono
font_italic = no
font_size = 24
html = yes
show_if = always
text = "Take a break<br /><br />when you're ready to resum - press SPACE"
x = 0
y = -96
z_index = 0

define
logger
data_logger
set
description
"Logs experimental data"
set
auto_log
yes

define
sequence
experiment
set
flush_keyboard
yes
set
description
"Runs a number of items in sequence"
run
DefineStimParam
always
run
welcome
always
run
start
always
run
trial_loop
always

define
sketchpad
fix
set
duration
1000
set
description
"Displays stimuli"
draw
textline
center = 1
color = "#ffffff"
font_bold = no
font_family = mono
font_italic = no
font_size = 30
html = yes
show_if = always
text = "+"
x = 0
y = 0
z_index = 0

define
sketchpad
flash1
set
duration
"[frame]*2"
set
description
"Displays stimuli"
draw
circle
color = white
fill = 1
penwidth = 23
r = 25
show_if = always
x = 0
y = 150
z_index = 0

define
sketchpad
flash2
set
duration
keypress
set
description
"Displays stimuli"
draw
circle
color = white
fill = 1
penwidth = 23
r = 25
show_if = always
x = 0
y = 150
z_index = 0

define
sketchpad
good
set
duration
500
set
description
"Displays stimuli"
draw
textline
center = 1
color = white
font_bold = no
font_family = mono
font_italic = no
font_size = 30
html = yes
show_if = always
text = "GOOD!<br />+<br />"
x = 0
y = 0
z_index = 0

define
advanced_delay
jitter_fixation
set
jitter_mode
Uniform
set
jitter
500
set
duration
750
set
description
"Waits for a specified duration"

define
advanced_delay
new_advanced_delay
set
jitter_mode
Uniform
set
jitter
0
set
duration
1000
set
description
"Waits for a specified duration"

define
keyboard_response
resp
set
timeout
infinite
set
flush
yes
set
event_type
keypress
set
duration
keypress
set
description
"Collects keyboard responses"
set
allowed_responses
"1;2"

define
keyboard_response
resum
set
timeout
infinite
set
flush
yes
set
event_type
keypress
set
duration
keypress
set
description
"Collects keyboard responses"
set
allowed_responses
SPACE

define
inline_script
setDuration
set
description
"Executes Python code"
___run__
# var.stim_delay = var.endTime + 50
# var.stim_delay = var.stimDur * 3 + var.SOA

# find a way to messure the frame of the monitor i neach trial
var.frameDur_ms = clock
__end__
set
_prepare
""

define
keyboard_response
start
set
timeout
infinite
set
flush
yes
set
event_type
keypress
set
duration
keypress
set
description
"Collects keyboard responses"
set
allowed_responses
SPACE

define
coroutines
stimPair
set
function_name
""
set
flush_keyboard
yes
set
end_after_item
""
set
duration
"[stim_delay]"
set
description
"Run items simultaneously"
run
Since_to_freshRate
end = 0
runif = always
start = 0
run
beep1
end = 0
runif = always
start = 0
run
flash1
end = 0
runif = always
start = 0
run
beep2
end = "[frameDur_ms]*[frames]"
runif = "[N_Bips] = 2"
start = "[frameDur_ms]*[frames]"
run
flash2
end = "[frameDur_ms]*[frames]"
runif = "[N_Flashes] = 2"
start = "[frameDur_ms]*[frames]"

define
coroutines
stimPair2
set
function_name
""
set
flush_keyboard
yes
set
end_after_item
""
set
duration
"[stimDur]"
set
description
"Run items simultaneously"
run
beep2
end = 0
runif = always
start = 0

define
inline_script
toLogResp
set
description
"Executes Python code"
___run__
# print("corrResp: " + str(vars.correct_response))

var.rt = var.response_time_resp / 1000.0
__end__
set
_prepare
""

define
loop
trial_loop
set
source_file
""
set
source
table
set
repeat
"[block_repeat]"
set
order
random
set
description
"Repeatedly runs another item"
set
cycles
16
set
continuous
no
set
break_if_on_first
yes
set
break_if
never
setcycle
0
SOA
24
setcycle
0
correct_response
1
setcycle
0
block_repeat
4
setcycle
0
N_Flashes
1
setcycle
0
N_Bips
2
setcycle
0
beep2onset
36
setcycle
0
stim2offset
48
setcycle
0
frames
2
setcycle
1
SOA
36
setcycle
1
correct_response
1
setcycle
1
block_repeat
4
setcycle
1
N_Flashes
1
setcycle
1
N_Bips
2
setcycle
1
beep2onset
48
setcycle
1
stim2offset
60
setcycle
1
frames
3
setcycle
2
SOA
60
setcycle
2
correct_response
1
setcycle
2
block_repeat
4
setcycle
2
N_Flashes
1
setcycle
2
N_Bips
2
setcycle
2
beep2onset
72
setcycle
2
stim2offset
84
setcycle
2
frames
5
setcycle
3
SOA
96
setcycle
3
correct_response
1
setcycle
3
block_repeat
4
setcycle
3
N_Flashes
1
setcycle
3
N_Bips
2
setcycle
3
beep2onset
108
setcycle
3
stim2offset
120
setcycle
3
frames
8
setcycle
4
SOA
144
setcycle
4
correct_response
1
setcycle
4
block_repeat
4
setcycle
4
N_Flashes
1
setcycle
4
N_Bips
2
setcycle
4
beep2onset
156
setcycle
4
stim2offset
168
setcycle
4
frames
12
setcycle
5
SOA
204
setcycle
5
correct_response
1
setcycle
5
block_repeat
4
setcycle
5
N_Flashes
1
setcycle
5
N_Bips
2
setcycle
5
beep2onset
216
setcycle
5
stim2offset
228
setcycle
5
frames
17
setcycle
6
SOA
276
setcycle
6
correct_response
1
setcycle
6
block_repeat
4
setcycle
6
N_Flashes
1
setcycle
6
N_Bips
2
setcycle
6
beep2onset
288
setcycle
6
stim2offset
300
setcycle
6
frames
23
setcycle
7
SOA
360
setcycle
7
correct_response
1
setcycle
7
block_repeat
4
setcycle
7
N_Flashes
1
setcycle
7
N_Bips
2
setcycle
7
beep2onset
372
setcycle
7
stim2offset
384
setcycle
7
frames
30
setcycle
8
SOA
24
setcycle
8
correct_response
1
setcycle
8
block_repeat
1
setcycle
8
N_Flashes
2
setcycle
8
N_Bips
2
setcycle
8
beep2onset
36
setcycle
8
stim2offset
48
setcycle
8
frames
2
setcycle
9
SOA
36
setcycle
9
correct_response
2
setcycle
9
block_repeat
1
setcycle
9
N_Flashes
2
setcycle
9
N_Bips
2
setcycle
9
beep2onset
48
setcycle
9
stim2offset
60
setcycle
9
frames
3
setcycle
10
SOA
60
setcycle
10
correct_response
2
setcycle
10
block_repeat
1
setcycle
10
N_Flashes
2
setcycle
10
N_Bips
2
setcycle
10
beep2onset
72
setcycle
10
stim2offset
84
setcycle
10
frames
5
setcycle
11
SOA
96
setcycle
11
correct_response
2
setcycle
11
block_repeat
1
setcycle
11
N_Flashes
2
setcycle
11
N_Bips
2
setcycle
11
beep2onset
108
setcycle
11
stim2offset
120
setcycle
11
frames
8
setcycle
12
SOA
144
setcycle
12
correct_response
2
setcycle
12
block_repeat
1
setcycle
12
N_Flashes
2
setcycle
12
N_Bips
2
setcycle
12
beep2onset
156
setcycle
12
stim2offset
168
setcycle
12
frames
12
setcycle
13
SOA
204
setcycle
13
correct_response
2
setcycle
13
block_repeat
1
setcycle
13
N_Flashes
2
setcycle
13
N_Bips
2
setcycle
13
beep2onset
216
setcycle
13
stim2offset
228
setcycle
13
frames
17
setcycle
14
SOA
276
setcycle
14
correct_response
2
setcycle
14
block_repeat
1
setcycle
14
N_Flashes
2
setcycle
14
N_Bips
2
setcycle
14
beep2onset
288
setcycle
14
stim2offset
300
setcycle
14
frames
23
setcycle
15
SOA
360
setcycle
15
correct_response
2
setcycle
15
block_repeat
1
setcycle
15
N_Flashes
2
setcycle
15
N_Bips
2
setcycle
15
beep2onset
372
setcycle
15
stim2offset
384
setcycle
15
frames
30
run
trials

define
sequence
trials
set
flush_keyboard
yes
set
description
"Runs a number of items in sequence"
run
setDuration
always
run
fix
always
run
jitter_fixation
always
run
stimPair
always
run
Print
always
run
resp
always
run
toLogResp
always
run
good
"[correct] = 1"
run
bad
"[correct] = 0"
run
break
"[count_trials] = 120"
run
resum
"[count_trials] = 120"
run
data_logger
always

define
sketchpad
welcome
set
start_response_interval
no
set
reset_variables
no
set
duration
keypress
set
description
"Displays stimuli"
draw
textline
center = 1
color = "#ffffff"
font_bold = no
font_family = serif
font_italic = no
font_size = 32
html = yes
show_if = always
text = "Press SPACE to start"
x = 10
y = -34
z_index = 0

