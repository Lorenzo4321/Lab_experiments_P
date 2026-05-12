"""
EyeLink 1000 Face Detection Experiment
Using PsychoPy and PyLink

Screen: 1024 × 768 pixels, 46.5° × 27° visual angle, 60 cm viewing distance
Face stimuli: 16.35° × 10.22° visual angle
"""

import pylink
import os
import random
import time
from psychopy import visual, core, event, gui, monitors
from psychopy.constants import FINISHED, PLAYING, STOPPED
import numpy as np

# ==============================================================================
# EXPERIMENT PARAMETERS
# ==============================================================================

# Debug mode - set to True to run without EyeLink connected
DEBUG_MODE = True  # Set to False when running with actual EyeLink

# Display parameters
SCREEN_WIDTH = 1024  # Monitor resolution
SCREEN_HEIGHT = 768  # Monitor resolution
MONITOR_DISTANCE = 60  # cm - distance from participant to screen
SCREEN_WIDTH_CM = 40.6  # Physical screen width in cm 
SCREEN_HEIGHT_CM = 30.4  # Physical screen height in cm 

# Timing parameters (in seconds)
FACE_DISPLAY_DURATION = 5.0  # 5000 ms
BLANK_FIXATION_DURATION = 1.0  # 1000 ms
DOT_ONSET_MIN = 3.1  # 3100 ms after face onset
DOT_ONSET_MAX = 4.5  # 4500 ms after face onset

# Validation parameters
FIXATION_TOLERANCE = 1.0  # degrees of visual angle

# Practice parameters
PRACTICE_MIN_CORRECT = 3
PRACTICE_TOTAL_TRIALS = 5
MAX_PRACTICE_SESSIONS = 2

# Main experiment parameters
N_EXPERIMENTAL_TRIALS = 32

# Stimulus parameters
# Interest area size: 16.35° × 10.22° visual angle
FACE_WIDTH_DEG = 16.35  # degrees of visual angle
FACE_HEIGHT_DEG = 10.22  # degrees of visual angle
# These will be converted to pixels based on monitor setup
DOT_RADIUS = 10  # pixels

# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================

class DummyEyeLink:
    """Dummy EyeLink class for testing without tracker"""
    def __init__(self):
        print("Running in DEBUG mode - no EyeLink connection")
    
    def openDataFile(self, fname):
        print(f"[DEBUG] Would open EDF file: {fname}")
    
    def sendCommand(self, cmd):
        pass
    
    def sendMessage(self, msg):
        print(f"[DEBUG] Message: {msg}")
    
    def setOfflineMode(self):
        pass
    
    def isConnected(self):
        return True
    
    def getTrackerVersionString(self):
        return "EyeLink 1000 5.0"
    
    def doTrackerSetup(self):
        print("[DEBUG] Calibration would run here")
    
    def exitCalibration(self):
        pass
    
    def startRecording(self, *args):
        return 0
    
    def stopRecording(self):
        pass
    
    def getNewestSample(self):
        return None
    
    def eyeAvailable(self):
        return -1
    
    def setOfflineMode(self):
        pass
    
    def closeDataFile(self):
        print("[DEBUG] Closing EDF file")
    
    def receiveDataFile(self, src, dest):
        print(f"[DEBUG] Would transfer {src} to {dest}")
    
    def close(self):
        print("[DEBUG] Closing tracker connection")

def pixels_to_degrees(pixels, monitor_distance, screen_width_cm, screen_width_pixels):
    """Convert pixels to degrees of visual angle"""
    pixels_per_cm = screen_width_pixels / screen_width_cm
    size_cm = pixels / pixels_per_cm
    degrees = 2 * np.degrees(np.arctan(size_cm / (2 * monitor_distance)))
    return degrees

def degrees_to_pixels(degrees, monitor_distance, screen_width_cm, screen_width_pixels):
    """Convert degrees of visual angle to pixels"""
    size_cm = 2 * monitor_distance * np.tan(np.radians(degrees / 2))
    pixels_per_cm = screen_width_pixels / screen_width_cm
    pixels = size_cm * pixels_per_cm
    return pixels

def calculate_face_size():
    """Calculate face size in pixels based on visual angle specifications"""
    face_width_pixels = degrees_to_pixels(
        FACE_WIDTH_DEG, 
        MONITOR_DISTANCE, 
        SCREEN_WIDTH_CM, 
        SCREEN_WIDTH
    )
    face_height_pixels = degrees_to_pixels(
        FACE_HEIGHT_DEG, 
        MONITOR_DISTANCE, 
        SCREEN_WIDTH_CM,  # Use width for consistency in pixels_per_cm calculation
        SCREEN_WIDTH
    )
    return (int(face_width_pixels), int(face_height_pixels))

def verify_display_parameters():
    """Verify that display parameters match specifications and print info"""
    # Calculate screen dimensions in degrees
    screen_width_deg = 2 * np.degrees(np.arctan(SCREEN_WIDTH_CM / (2 * MONITOR_DISTANCE)))
    screen_height_deg = 2 * np.degrees(np.arctan(SCREEN_HEIGHT_CM / (2 * MONITOR_DISTANCE)))
    
    # Calculate face size in pixels
    face_width_pix, face_height_pix = calculate_face_size()
    
    print("\n" + "="*60)
    print("DISPLAY CONFIGURATION")
    print("="*60)
    print(f"Screen resolution: {SCREEN_WIDTH} × {SCREEN_HEIGHT} pixels")
    print(f"Physical screen size: {SCREEN_WIDTH_CM:.1f} × {SCREEN_HEIGHT_CM:.1f} cm")
    print(f"Viewing distance: {MONITOR_DISTANCE} cm")
    print(f"Screen size in visual angle: {screen_width_deg:.1f}° × {screen_height_deg:.1f}°")
    print(f"  (Target: 46.5° × 27°)")
    print(f"\nFace/Interest Area dimensions:")
    print(f"  Visual angle: {FACE_WIDTH_DEG}° × {FACE_HEIGHT_DEG}°")
    print(f"  Pixels: {face_width_pix} × {face_height_pix} pixels")
    print("="*60 + "\n")

def setup_eyelink(win, edf_fname):
    """Initialize and configure EyeLink tracker"""
    
    if DEBUG_MODE:
        print("\n" + "="*50)
        print("RUNNING IN DEBUG MODE - NO EYELINK CONNECTED")
        print("="*50 + "\n")
        return DummyEyeLink()
    
    try:
        el_tracker = pylink.EyeLink("100.1.1.1")
    except RuntimeError:
        print("Could not connect to tracker. Make sure it's on and connected.")
        core.quit()
    
    # Open EDF file on Host PC
    try:
        el_tracker.openDataFile(edf_fname)
    except RuntimeError as err:
        print(f'Error opening EDF file: {err}')
        el_tracker.close()
        core.quit()
    
    # Set file preamble
    preamble = f"RECORDED BY PsychoPy\nDot Detection Task"
    el_tracker.sendCommand(f"add_file_preamble_text '{preamble}'")
    
    # Configure tracker
    el_tracker.setOfflineMode()
    
    # Get tracker version and set sampling rate
    eyelink_ver = 0
    if el_tracker.isConnected():
        vstr = el_tracker.getTrackerVersionString()
        eyelink_ver = int(vstr.split()[-1].split('.')[0])
        print(f'Running experiment on EyeLink {eyelink_ver}')
    
    # Set sampling rate (1000 Hz for EyeLink 1000)
    el_tracker.sendCommand("sample_rate 1000")
    
    # Set link and file event/sample data
    file_event_flags = 'LEFT,RIGHT,FIXATION,SACCADE,BLINK,MESSAGE,BUTTON,INPUT'
    link_event_flags = 'LEFT,RIGHT,FIXATION,SACCADE,BLINK,BUTTON,INPUT'
    
    if eyelink_ver >= 4:
        file_sample_flags = 'LEFT,RIGHT,GAZE,HREF,RAW,AREA,HTARGET,GAZERES,BUTTON,STATUS,INPUT'
        link_sample_flags = 'LEFT,RIGHT,GAZE,GAZERES,AREA,HTARGET,STATUS,INPUT'
    else:
        file_sample_flags = 'LEFT,RIGHT,GAZE,HREF,RAW,AREA,GAZERES,BUTTON,STATUS,INPUT'
        link_sample_flags = 'LEFT,RIGHT,GAZE,GAZERES,AREA,STATUS,INPUT'
    
    el_tracker.sendCommand(f"file_event_filter = {file_event_flags}")
    el_tracker.sendCommand(f"file_sample_data = {file_sample_flags}")
    el_tracker.sendCommand(f"link_event_filter = {link_event_flags}")
    el_tracker.sendCommand(f"link_sample_data = {link_sample_flags}")
    
    # Set screen coordinates
    scn_width, scn_height = win.size
    el_coords = f"screen_pixel_coords = 0 0 {scn_width - 1} {scn_height - 1}"
    el_tracker.sendCommand(el_coords)
    el_tracker.sendMessage(f"DISPLAY_COORDS 0 0 {scn_width - 1} {scn_height - 1}")
    
    return el_tracker

def run_calibration(el_tracker, win):
    """Run calibration and validation"""
    
    if DEBUG_MODE:
        print("[DEBUG] Skipping calibration in debug mode")
        core.wait(1.0)  # Brief pause to simulate calibration
        return el_tracker
    
    # Set up calibration graphics
    genv = pylink.EyeLinkCoreGraphicsPsychoPy(el_tracker, win)
    pylink.openGraphicsEx(genv)
    
    # Calibration type: 9-point
    el_tracker.sendCommand("calibration_type = HV9")
    
    # Run calibration
    try:
        el_tracker.doTrackerSetup()
    except RuntimeError as err:
        print(f'Calibration error: {err}')
        el_tracker.exitCalibration()
    
    return el_tracker

def drift_correct(el_tracker, win, position=(0, 0), tolerance_deg=1.0):
    """
    Perform drift correction/validation at specified position
    Returns True if validation passed, False otherwise
    """
    
    if DEBUG_MODE:
        # In debug mode, just show fixation briefly and pass
        fixation = visual.Circle(win, radius=10, fillColor='white', lineColor='white', pos=position)
        fixation.draw()
        win.flip()
        core.wait(0.5)
        return True
    
    # Convert tolerance from degrees to pixels
    scn_width, scn_height = win.size
    # Use actual screen dimensions
    tolerance_pix = degrees_to_pixels(tolerance_deg, MONITOR_DISTANCE, SCREEN_WIDTH_CM, scn_width)
    
    # Draw fixation point
    fixation = visual.Circle(win, radius=10, fillColor='white', lineColor='white', pos=position)
    fixation.draw()
    win.flip()
    
    # Perform drift correction
    try:
        # Get current gaze position
        el_tracker.sendMessage("DRIFT_CHECK")
        
        # Start recording to get gaze sample
        error = el_tracker.startRecording(1, 1, 1, 1)
        if error:
            return False
        
        core.wait(0.1)        
        # Get gaze position
        sample = el_tracker.getNewestSample()
        
        if sample is not None:
            if el_tracker.eyeAvailable() == 1:  # Right eye
                gaze_x = sample.getRightEye().getGaze()[0]
                gaze_y = sample.getRightEye().getGaze()[1]
            elif el_tracker.eyeAvailable() == 0:  # Left eye
                gaze_x = sample.getLeftEye().getGaze()[0]
                gaze_y = sample.getLeftEye().getGaze()[1]
            else:
                el_tracker.stopRecording()
                return False
            
            # Convert screen center to tracker coordinates
            center_x = scn_width / 2
            center_y = scn_height / 2
            
            # Calculate deviation
            deviation = np.sqrt((gaze_x - center_x)**2 + (gaze_y - center_y)**2)
            
            el_tracker.stopRecording()
            
            # Check if within tolerance
            if deviation <= tolerance_pix:
                return True
            else:
                # Play error beep
                from psychopy import sound
                error_beep = sound.Sound(800, secs=0.2)
                error_beep.play()
                core.wait(0.2)
                return False
        else:
            el_tracker.stopRecording()
            return False
            
    except Exception as e:
        print(f"Drift correction error: {e}")
        el_tracker.stopRecording()
        return False

def run_trial_OG(el_tracker, win, trial_num, face_images, is_practice=False):
    """
    Run a single trial
    
    Parameters:
    - el_tracker: EyeLink tracker object
    - win: PsychoPy window
    - trial_num: trial number
    - face_images: list of 4 face image paths or stimuli
    - is_practice: whether this is a practice trial
    
    Returns:
    - success: whether trial was completed successfully
    """
    
    # Calculate face size in pixels
    face_size = calculate_face_size()
    
    # Drift correction loop
    drift_passed = False
    calibration_count = 0
    max_calibrations = 3
    
    while not drift_passed and calibration_count < max_calibrations:
        drift_passed = drift_correct(el_tracker, win, tolerance_deg=FIXATION_TOLERANCE)
        
        if not drift_passed:
            calibration_count += 1
            if calibration_count < max_calibrations:
                # Re-run calibration
                run_calibration(el_tracker, win)
            else:
                print(f"Failed drift correction after {max_calibrations} attempts")
                return False
    
    # Create face stimuli in 2x2 grid
    DOT_JITTER_RANGE = 50  # pixels
    positions = [(-200, 200), (200, 200), (-200, -200), (200, -200)]  # Top-left, top-right, bottom-left, bottom-right
    
    face_stims = []
    for i, (face_img, pos) in enumerate(zip(face_images, positions)):
        if isinstance(face_img, str):
            stim = visual.ImageStim(win, image=face_img, pos=pos, size=face_size)
        else:
            stim = face_img
            stim.pos = pos
            stim.size = face_size
        face_stims.append(stim)
    
    # Create dot stimulus (initially invisible)
    base_position = random.choice(positions)  # Choose which face (e.g., top-left)
    jitter_x = random.uniform(-DOT_JITTER_RANGE, DOT_JITTER_RANGE)        # Random offset in X
    jitter_y = random.uniform(-DOT_JITTER_RANGE, DOT_JITTER_RANGE)        # Random offset in Y
    dot_position = (base_position[0] + jitter_x, base_position[1] + jitter_y)
    dot = visual.Circle(win, radius=DOT_RADIUS, fillColor='grey', lineColor='black', 
                       pos=dot_position, opacity=0)
    
    # Determine random dot onset time
    dot_onset_time = random.uniform(DOT_ONSET_MIN, DOT_ONSET_MAX)
    
    # Start recording
    el_tracker.sendMessage(f"TRIAL_START {trial_num}")
    if is_practice:
        el_tracker.sendMessage("PRACTICE_TRIAL")
    
    error = el_tracker.startRecording(1, 1, 1, 1)
    if error:
        print("Recording error")
        return False
    
    core.wait(0.1)    
    
    # Show faces
    trial_clock = core.Clock()
    trial_clock.reset()
    
    dot_shown = False
    response_made = False
    response_time = None
    
    while trial_clock.getTime() < FACE_DISPLAY_DURATION:
        # Draw all faces
        for face_stim in face_stims:
            face_stim.draw()
        
        # Show dot if it's time
        if trial_clock.getTime() >= dot_onset_time and not dot_shown:
            dot.opacity = 1
            dot_shown = True
            el_tracker.sendMessage(f"DOT_ONSET {dot_onset_time:.3f} POS_X_{dot_position[0]}_Y_{dot_position[1]}")
        
        if dot_shown:
            dot.draw()
        
        win.flip()
        
        # Check for response
        if not response_made:
            keys = event.getKeys(keyList=['left', 'right'], timeStamped=trial_clock)
            if keys:
                response_made = True
                response_time = keys[0][1]
                el_tracker.sendMessage(f"RESPONSE {response_time:.3f}")
    
    # Blank fixation period
    fixation = visual.Circle(win, radius=10, fillColor='white', lineColor='white')
    fixation.draw()
    win.flip()
    
    el_tracker.sendMessage("BLANK_FIXATION_START")
    core.wait(BLANK_FIXATION_DURATION)
    el_tracker.sendMessage("BLANK_FIXATION_END")
    
    # Stop recording
    el_tracker.stopRecording()
    el_tracker.sendMessage(f"TRIAL_END {trial_num}")
    
    # Calculate if response was correct (within reasonable time after dot)
    correct = False
    if response_made and response_time is not None:
        rt = response_time - dot_onset_time
        if 0.1 < rt < 2.0:  # Response between 100ms and 2000ms after dot
            correct = True
    
    return correct

def run_trial(el_tracker, win, trial_num, face_images, is_practice=False):
    """
    Run a single trial
    
    Parameters:
    - el_tracker: EyeLink tracker object
    - win: PsychoPy window
    - trial_num: trial number
    - face_images: list of 4 face image paths or stimuli
    - is_practice: whether this is a practice trial
    
    Returns:
    - success: whether trial was completed successfully
    """
    
    # Calculate face size in pixels
    face_size = calculate_face_size()
    
    # Drift correction loop
    drift_passed = False
    calibration_count = 0
    max_calibrations = 3
    
    while not drift_passed and calibration_count < max_calibrations:
        drift_passed = drift_correct(el_tracker, win, tolerance_deg=FIXATION_TOLERANCE)
        
        if not drift_passed:
            calibration_count += 1
            if calibration_count < max_calibrations:
                # Re-run calibration
                run_calibration(el_tracker, win)
            else:
                print(f"Failed drift correction after {max_calibrations} attempts")
                return False
    
    # Create face stimuli in 2x2 grid
    DOT_JITTER_RANGE = 50  # pixels
    positions = [(-200, 200), (200, 200), (-200, -200), (200, -200)]  # Top-left, top-right, bottom-left, bottom-right
    
    face_stims = []
    for i, (face_img, pos) in enumerate(zip(face_images, positions)):
        if isinstance(face_img, str):
            stim = visual.ImageStim(win, image=face_img, pos=pos, size=face_size)
        else:
            stim = face_img
            stim.pos = pos
            stim.size = face_size
        face_stims.append(stim)
    
    # Create dot stimulus (initially invisible)
    base_position = random.choice(positions)  # Choose which face (e.g., top-left)
    jitter_x = random.uniform(-DOT_JITTER_RANGE, DOT_JITTER_RANGE)        # Random offset in X
    jitter_y = random.uniform(-DOT_JITTER_RANGE, DOT_JITTER_RANGE)        # Random offset in Y
    dot_position = (base_position[0] + jitter_x, base_position[1] + jitter_y)
    dot = visual.Circle(win, radius=DOT_RADIUS, fillColor='grey', lineColor='black', 
                       pos=dot_position, opacity=0)
    
    # Determine if dot is on left or right side of screen
    dot_side = 'right' if dot_position[0] > 0 else 'left'
    
    # Determine random dot onset time
    dot_onset_time = random.uniform(DOT_ONSET_MIN, DOT_ONSET_MAX)
    
    # Start recording
    el_tracker.sendMessage(f"TRIAL_START {trial_num}")
    if is_practice:
        el_tracker.sendMessage("PRACTICE_TRIAL")
    
    error = el_tracker.startRecording(1, 1, 1, 1)
    if error:
        print("Recording error")
        return False
    
    core.wait(0.1)    
    
    # Show faces
    trial_clock = core.Clock()
    trial_clock.reset()
    
    dot_shown = False
    response_made = False
    response_time = None
    response_key = None
    
    # Continue trial for full duration regardless of response
    while trial_clock.getTime() < FACE_DISPLAY_DURATION:
        # Draw all faces
        for face_stim in face_stims:
            face_stim.draw()
        
        # Show dot if it's time
        if trial_clock.getTime() >= dot_onset_time and not dot_shown:
            dot.opacity = 1
            dot_shown = True
            el_tracker.sendMessage(f"DOT_ONSET {dot_onset_time:.3f} POS_X_{dot_position[0]}_Y_{dot_position[1]} SIDE_{dot_side}")
        
        if dot_shown:
            dot.draw()
        
        win.flip()
        
        # Check for response (but don't end trial)
        if not response_made:
            keys = event.getKeys(keyList=['left', 'right'], timeStamped=trial_clock)
            if keys:
                response_made = True
                response_key = keys[0][0]
                response_time = keys[0][1]
                el_tracker.sendMessage(f"RESPONSE {response_key} {response_time:.3f}")
    
    # Blank fixation period
    fixation = visual.Circle(win, radius=10, fillColor='white', lineColor='white')
    fixation.draw()
    win.flip()
    
    el_tracker.sendMessage("BLANK_FIXATION_START")
    core.wait(BLANK_FIXATION_DURATION)
    el_tracker.sendMessage("BLANK_FIXATION_END")
    
    # Stop recording
    el_tracker.stopRecording()
    el_tracker.sendMessage(f"TRIAL_END {trial_num}")
    
    # Calculate if response was correct
    correct = False
    if response_made and response_time is not None:
        rt = response_time - dot_onset_time
        # Check if response matches dot side and is within reasonable time
        if (response_key == 'left' and dot_side == 'left') or \
            (response_key == 'right' and dot_side == 'right'):
            correct = True
    
        trial_data = {
        'trial_num': trial_num,
        'is_practice': is_practice,
        'face1': face_images[0],
        'face2': face_images[1],
        'face3': face_images[2],
        'face4': face_images[3],
        'dot_onset_time': dot_onset_time,
        'dot_position_x': dot_position[0],
        'dot_position_y': dot_position[1],
        'dot_side': dot_side,
        'response_key': response_key if response_made else None,
        'response_time': response_time if response_made else None,
        'reaction_time': rt,
        'correct': correct
    }
    
    return trial_data

def run_practice(el_tracker, win, practice_faces):
    """
    Run practice session(s)
    Returns True if participant passes practice
    """
    session_count = 0
    
    while session_count < MAX_PRACTICE_SESSIONS:
        # Instructions
        instructions = visual.TextStim(win, 
            text=f"Practice Session {session_count + 1}\n\n"
                 "You will see 4 faces on the screen.\n"
                 "A red dot will appear on one of them.\n"
                 "Press left if the dot is on the left, and right if the dot is on the right as quickly as possible when you see the dot.\n\n"
                 "Press SPACE to begin.",
            height=30, wrapWidth=1000)
        instructions.draw()
        win.flip()
        event.waitKeys(keyList=['space'])
        
        # Run 5 practice trials
        correct_count = 0
        for trial in range(PRACTICE_TOTAL_TRIALS):
            # Select random 4 faces for this trial
            trial_faces = random.sample(practice_faces, 4)
            
            trial_data = run_trial(el_tracker, win, f"practice_{session_count}_{trial}", 
                              trial_faces, is_practice=True)
            
            if trial_data and trial_data['correct'] == 1:
                correct_count += 1
            
            # Brief inter-trial interval
            win.flip()
            core.wait(0.5)
        
        # Check if passed
        if correct_count >= PRACTICE_MIN_CORRECT:
            feedback = visual.TextStim(win,
                text=f"Practice complete!\n\n"
                     f"You got {correct_count} out of {PRACTICE_TOTAL_TRIALS} correct.\n\n"
                     "Press SPACE to continue to the main experiment.",
                height=30, wrapWidth=1000)
            feedback.draw()
            win.flip()
            event.waitKeys(keyList=['space'])
            return True
        else:
            session_count += 1
            if session_count < MAX_PRACTICE_SESSIONS:
                feedback = visual.TextStim(win,
                    text=f"You got {correct_count} out of {PRACTICE_TOTAL_TRIALS} correct.\n\n"
                         "Let's try another practice session.\n\n"
                         "Press SPACE to continue.",
                    height=30, wrapWidth=1000)
                feedback.draw()
                win.flip()
                event.waitKeys(keyList=['space'])
    
    # Failed practice after max sessions
    feedback = visual.TextStim(win,
        text="Practice session complete.\n\n"
             "Press SPACE to continue to the main experiment.",
        height=30, wrapWidth=1000)
    feedback.draw()
    win.flip()
    event.waitKeys(keyList=['space'])
    return False

# ==============================================================================
# MAIN EXPERIMENT
# ==============================================================================

def main():
    # Verify and display configuration
    verify_display_parameters()
    
    # Get participant info
    exp_info = {'Participant ID': '', 'Session': '001'}
    dlg = gui.DlgFromDict(dictionary=exp_info, title='Face Detection Experiment')
    if not dlg.OK:
        core.quit()
    
    # Create data folder if it doesn't exist
    if not os.path.exists('data'):
        os.makedirs('data')
    
    # EDF filename (must be <= 8 characters + .edf)
    edf_fname = f"{exp_info['Participant ID'][:4]}{exp_info['Session']}.edf"
    
    # Create behavioral data filename
    from datetime import datetime
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    behavioral_fname = os.path.join('data', 
                                   f"{exp_info['Participant ID']}_sess{exp_info['Session']}_{timestamp}_behavioral.csv")
    
    # Set up window
    win = visual.Window(
        size=(SCREEN_WIDTH, SCREEN_HEIGHT),
        fullscr=not DEBUG_MODE,  # Windowed mode in debug
        screen=0,
        allowGUI=False,
        color=[-1, -1, -1],
        units='pix',
    )
    
    # Hide mouse cursor
    win.mouseVisible = False
    
    # Initialize EyeLink
    el_tracker = setup_eyelink(win, edf_fname)
    
    # Run calibration
    run_calibration(el_tracker, win)
    
    # Load face stimuli
    # YOU NEED TO REPLACE THIS WITH YOUR ACTUAL FACE IMAGE PATHS
    practice_face_folder = "practice_faces"
    experimental_face_folder = "experimental_faces"
    
    # Example: Load practice faces
    practice_faces = []
    if os.path.exists(practice_face_folder):
        practice_face_files = [os.path.join(practice_face_folder, f) 
                              for f in os.listdir(practice_face_folder) 
                              if f.endswith(('.jpg', '.png', '.bmp'))]
        practice_faces = practice_face_files
    else:
        print(f"Warning: Practice face folder '{practice_face_folder}' not found!")
        print("Please create the folder and add practice face images.")
        el_tracker.close()
        win.close()
        core.quit()


    # Read trial order from CSV
    # dataSource = "experiment_design.csv"
    # trial_face_list = []
    # with open(dataSource, 'r') as f:
    #     reader = csv.DictReader(f)
    #     for row in reader:
    #         # Assuming CSV has columns: trial, face1, face2, face3, face4
    #         trial_faces = [row['loc1'], row['loc2'], row['loc3'], row['loc4']]
    #         trial_face_list.append(trial_faces)

    # # Load experimental faces
    # experimental_faces = []
    # if os.path.exists(experimental_face_folder):
    #     experimental_face_files = [os.path.join(experimental_face_folder, f) 
    #                               for f in os.listdir(experimental_face_folder) 
    #                               if f.endswith(('.jpg', '.png', '.bmp'))]
    #     experimental_faces = experimental_face_files
    # else:
    #     print(f"Warning: Experimental face folder '{experimental_face_folder}' not found!")
    #     print("Please create the folder and add experimental face images.")
    #     el_tracker.close()
    #     win.close()
    #     core.quit()
    
    # Initialize list to store all behavioral data
    all_behavioral_data = []
    
    # Run practice
    print("Running practice trials...")
    practice_data = run_practice(el_tracker, win, practice_faces)

    # Main experiment instructions
    instructions = visual.TextStim(win,
        text="Main Experiment\n\n"
             "Press SPACE to begin.",
        height=30, wrapWidth=1000)
    instructions.draw()
    win.flip()
    event.waitKeys(keyList=['space'])
    
    # Run experimental trials
    # for trial_num, trial_faces in enumerate(trial_face_list):
    #     trial_data = run_trial(el_tracker, win, trial_num, trial_faces, is_practice=False)

        # if trial_data:
        # # Add participant info to each trial
        # trial_data['participant_id'] = exp_info['Participant ID']
        # trial_data['session'] = exp_info['Session']
        # all_behavioral_data.append(trial_data)
        
    #     # Brief inter-trial interval
    #     win.flip()
    #     core.wait(0.5)
        
    #     # Allow escape
    #     if 'escape' in event.getKeys():
        # Save behavioral data to CSV
            # if all_behavioral_data:
            #     fieldnames = ['participant_id', 'session', 'trial_num', 'is_practice', 
            #                 'face1', 'face2', 'face3', 'face4',
            #                 'dot_onset_time', 'dot_position_x', 'dot_position_y', 'dot_side',
            #                 'response_key', 'response_time', 'reaction_time', 'correct']
                
            #     with open(behavioral_fname, 'w', newline='') as f:
            #         writer = csv.DictWriter(f, fieldnames=fieldnames)
            #         writer.writeheader()
            #         writer.writerows(all_behavioral_data)
                
            #     print(f"Behavioral data saved to: {behavioral_fname}")
    #         local_edf = os.path.join('data', f"{exp_info['Participant ID']}_{exp_info['Session']}.edf")
    #         try:
    #             el_tracker.receiveDataFile(edf_fname, local_edf)
    #             print(f"EDF file saved to: {local_edf}")
    #         except RuntimeError as error:
    #             print(f"Error transferring EDF file: {error}")
    #         break        


    # End experiment
    el_tracker.sendMessage("EXPERIMENT_END")
    
    # Close EDF file and transfer
    el_tracker.setOfflineMode()
    core.wait(0.1)
    el_tracker.closeDataFile()
    
        # Save behavioral data to CSV
    if all_behavioral_data:
        fieldnames = ['participant_id', 'session', 'trial_num', 'is_practice', 
                     'face1', 'face2', 'face3', 'face4',
                     'dot_onset_time', 'dot_position_x', 'dot_position_y', 'dot_side',
                     'response_key', 'response_time', 'reaction_time', 'correct']
        
        with open(behavioral_fname, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(all_behavioral_data)
        
        print(f"Behavioral data saved to: {behavioral_fname}")

    # Transfer EDF file
    local_edf = os.path.join('data', f"{exp_info['Participant ID']}_{exp_info['Session']}.edf")
    try:
        el_tracker.receiveDataFile(edf_fname, local_edf)
        print(f"EDF file saved to: {local_edf}")
    except RuntimeError as error:
        print(f"Error transferring EDF file: {error}")
    
    # Close connection
    el_tracker.close()
    
    # Thank you message
    thanks = visual.TextStim(win, text="Thank you for participating!\n\nPress any key to exit.", 
                           height=30)
    thanks.draw()
    win.flip()
    event.waitKeys()
    
    # Clean up
    win.close()
    core.quit()

if __name__ == "__main__":
    main()
