#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2025.2.0),
    on Wed Oct 15 10:44:28 2025
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
prefs.hardware['audioLib'] = 'ptb'
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

from psychopy import visual, core, event, data, gui
import random
import os

# ============================================================================
# SETUP AND CONFIGURATION
# ============================================================================
from psychopy import visual, core, event, data, gui
import random
import os

# ============================================================================
# SETUP AND CONFIGURATION
# ============================================================================

# Create dialog for participant info
exp_info = {'participant': '', 'session': '001'}
dlg = gui.DlgFromDict(dictionary=exp_info, title='Stroop Task')
if not dlg.OK:
    core.quit()

# Create window
win = visual.Window([1024, 768], fullscr=False, color='black', units='pix')

# Define colors and words for Stroop task
colors = ['red', 'blue', 'green', 'yellow']
color_map = {'red': [1, -1, -1], 'blue': [-1, -1, 1], 
             'green': [-1, 1, -1], 'yellow': [1, 1, -1]}

# ============================================================================
# EXPERIMENTAL DESIGN
# ============================================================================

# 2x2 design: Reward vs Punishment × High vs Low magnitude
conditions = [
    {'type': 'reward', 'magnitude': 'high', 'correct_points': 10, 'incorrect_points': 0},
    {'type': 'reward', 'magnitude': 'low', 'correct_points': 2, 'incorrect_points': 0},
    {'type': 'punishment', 'magnitude': 'high', 'correct_points': 0, 'incorrect_points': -10},
    {'type': 'punishment', 'magnitude': 'low', 'correct_points': 0, 'incorrect_points': -2}
]

# Create trial list: 6 Stroop trials per condition
trials = []
for condition in conditions:
    for trial_num in range(6):
        # Create congruent and incongruent trials
        word = random.choice(colors)
        ink_color = random.choice(colors)
        
        trials.append({
            'condition_type': condition['type'],
            'magnitude': condition['magnitude'],
            'correct_points': condition['correct_points'],
            'incorrect_points': condition['incorrect_points'],
            'word': word,
            'ink_color': ink_color,
            'congruent': word == ink_color,
            'correct_response': ink_color
        })

# Randomize trial order
random.shuffle(trials)

# ============================================================================
# STIMULI PREPARATION
# ============================================================================

# Text stimuli
stroop_stim = visual.TextStim(win, height=60, font='Arial', bold=True)
feedback_stim = visual.TextStim(win, height=40, color='white')
instruction_stim = visual.TextStim(win, height=30, color='white', wrapWidth=900)
fixation = visual.TextStim(win, text='+', height=50, color='white')

# Neutral word for face presentation
neutral_word = visual.TextStim(win, text='NEUTRAL', height=30, color='white', pos=(0, -200))

# Face image stimulus (placeholder - you'll need actual face images)
# Place face images (face1.jpg, face2.jpg, etc.) in a 'faces' folder
face_stim = visual.ImageStim(win, size=[300, 400], pos=(0, 50))

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Print current working directory and script directory for debugging
print(f"Current working directory: {os.getcwd()}")
print(f"Script directory: {script_dir}")

# Generate or load face images
face_folder = os.path.join(script_dir, 'faces')
print(f"Looking for faces folder at: {face_folder}")

if not os.path.exists(face_folder):
    os.makedirs(face_folder)
    instruction_stim.text = f"Created faces folder at:\n{face_folder}\n\nPlease place neutral face images (face1.jpg, face2.jpg, etc.) in this folder and restart.\n\nPress any key to exit."
    instruction_stim.draw()
    win.flip()
    event.waitKeys()
    core.quit()

# Get list of face images
face_images = [os.path.join(face_folder, f) for f in os.listdir(face_folder) 
               if f.endswith(('.jpg', '.png', '.jpeg'))]
print(f"Found {len(face_images)} face images")

if len(face_images) == 0:
    instruction_stim.text = f"No face images found in:\n{face_folder}\n\nPlease add face images (.jpg, .png, or .jpeg) and restart.\n\nPress any key to exit."
    instruction_stim.draw()
    win.flip()
    event.waitKeys()
    core.quit()
else:
    print(f"Face images found: {face_images}")

# Assign faces to trials (ensure enough faces or repeat)
for i, trial in enumerate(trials):
    trial['face_image'] = face_images[i % len(face_images)]

# ============================================================================
# DATA STORAGE
# ============================================================================

# Create data file
data_folder = os.path.join(script_dir, 'data')
if not os.path.exists(data_folder):
    os.makedirs(data_folder)

filename = os.path.join(data_folder, f"{exp_info['participant']}_{exp_info['session']}_stroop")

thisExp = data.ExperimentHandler(
    name='Stroop_Task',
    extraInfo=exp_info,
    dataFileName=filename
)

# Store face-word associations for cued recall
face_word_pairs = []

# ============================================================================
# INSTRUCTIONS
# ============================================================================

instruction_text = """STROOP TASK

You will see color words presented in colored ink.

Your task: Press the key corresponding to the INK COLOR, not the word.

Keys:
R = Red
B = Blue
G = Green
Y = Yellow

You have 3 seconds to respond.

You will earn or lose points based on your performance.

After each response, you'll see a face with a word. 
Try to remember which face goes with which word.

Press SPACE to begin."""

instruction_stim.text = instruction_text
instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# ============================================================================
# MAIN STROOP TASK
# ============================================================================

total_score = 0
clock = core.Clock()

for trial_num, trial in enumerate(trials):
    # Add trial to experiment handler
    thisExp.addData('trial_num', trial_num + 1)
    thisExp.addData('condition_type', trial['condition_type'])
    thisExp.addData('magnitude', trial['magnitude'])
    thisExp.addData('word', trial['word'])
    thisExp.addData('ink_color', trial['ink_color'])
    thisExp.addData('congruent', trial['congruent'])
    
    # Fixation (500ms)
    fixation.draw()
    win.flip()
    core.wait(0.5)
    
    # Present Stroop stimulus
    stroop_stim.text = trial['word'].upper()
    stroop_stim.color = color_map[trial['ink_color']]
    stroop_stim.draw()
    win.flip()
    
    # Record response (3 second timeout)
    clock.reset()
    keys = event.waitKeys(maxWait=3.0, keyList=['r', 'b', 'g', 'y', 'escape'], timeStamped=clock)
    
    if keys:
        response_key, rt = keys[0]
        if response_key == 'escape':
            core.quit()
    else:
        response_key = None
        rt = None
    
    # Determine accuracy and points
    key_to_color = {'r': 'red', 'b': 'blue', 'g': 'green', 'y': 'yellow'}
    
    if response_key and response_key in key_to_color:
        response_color = key_to_color[response_key]
        correct = response_color == trial['correct_response']
    else:
        correct = False
    
    # Calculate points earned/lost
    if correct:
        points_change = trial['correct_points']
    else:
        points_change = trial['incorrect_points']
    
    total_score += points_change
    
    # Store data
    thisExp.addData('response_key', response_key)
    thisExp.addData('response_color', key_to_color.get(response_key, 'none'))
    thisExp.addData('rt', rt)
    thisExp.addData('correct', correct)
    thisExp.addData('points_change', points_change)
    thisExp.addData('total_score', total_score)
    
    # Feedback (1 second)
    if correct:
        feedback_text = f"Correct! {points_change:+d} points"
        feedback_color = 'green'
    else:
        feedback_text = f"Incorrect! {points_change:+d} points"
        feedback_color = 'red'
    
    feedback_stim.text = f"{feedback_text}\nTotal Score: {total_score}"
    feedback_stim.color = feedback_color
    feedback_stim.draw()
    win.flip()
    core.wait(1.0)
    
    # Present face with neutral word (5 seconds)
    face_stim.image = trial['face_image']
    face_stim.draw()
    neutral_word.draw()
    win.flip()
    core.wait(5.0)
    
    # Store face-word pair for cued recall
    face_word_pairs.append({
        'face_image': trial['face_image'],
        'word': trial['word']
    })
    
    thisExp.addData('face_image', trial['face_image'])
    thisExp.nextEntry()

# ============================================================================
# CUED RECALL TASK
# ============================================================================

# Instructions for cued recall
instruction_stim.text = """MEMORY TEST

You will now see the faces again.

For each face, type the COLOR WORD that appeared with it during the task.

Press ENTER after typing each word.

Press SPACE to begin."""

instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# Shuffle face-word pairs for recall
random.shuffle(face_word_pairs)

# Text input stimulus
input_stim = visual.TextStim(win, text='', height=30, color='white', pos=(0, -250))
prompt_stim = visual.TextStim(win, text='What word went with this face?', 
                               height=25, color='white', pos=(0, -200))

recall_data = []

for pair in face_word_pairs:
    # Show face
    face_stim.image = pair['face_image']
    face_stim.draw()
    prompt_stim.draw()
    input_stim.text = ''
    input_stim.draw()
    win.flip()
    
    # Collect typed response
    response = ''
    while True:
        keys = event.getKeys()
        for key in keys:
            if key == 'return':
                # Submit response
                recall_correct = response.lower() == pair['word'].lower()
                recall_data.append({
                    'face': pair['face_image'],
                    'correct_word': pair['word'],
                    'response': response,
                    'correct': recall_correct
                })
                
                # Record to experiment handler
                thisExp.addData('recall_face', pair['face_image'])
                thisExp.addData('recall_correct_word', pair['word'])
                thisExp.addData('recall_response', response)
                thisExp.addData('recall_correct', recall_correct)
                thisExp.nextEntry()
                
                break
            elif key == 'backspace':
                response = response[:-1]
            elif key == 'escape':
                core.quit()
            elif len(key) == 1:
                response += key
        
        if 'return' in [k for k in keys]:
            break
        
        # Update display
        face_stim.draw()
        prompt_stim.draw()
        input_stim.text = response
        input_stim.draw()
        win.flip()

# ============================================================================
# END OF EXPERIMENT
# ============================================================================

# Calculate recall accuracy
total_recall = len(recall_data)
correct_recall = sum([1 for item in recall_data if item['correct']])
recall_accuracy = (correct_recall / total_recall * 100) if total_recall > 0 else 0

# Final feedback
instruction_stim.text = f"""EXPERIMENT COMPLETE!

Final Stroop Score: {total_score}
Recall Accuracy: {correct_recall}/{total_recall} ({recall_accuracy:.1f}%)

Thank you for participating!

Press SPACE to exit."""

instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# Save data and close
thisExp.saveAsWideText(filename + '.csv')
thisExp.saveAsPickle(filename)
thisExp.abort()

win.close()
core.quit()
