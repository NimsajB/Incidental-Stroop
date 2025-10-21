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

from psychopy import visual, core, event, data, gui
import random
import os

# Set working directory to script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))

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
# EXPERIMENTAL DESIGN - BLOCKED
# ============================================================================

# 2x2 design: Reward vs Punishment × High vs Low magnitude
# Now organized into blocks
blocks = [
    {'type': 'reward', 'magnitude': 'high', 'correct_points': 10, 'incorrect_points': 0,
     'name': 'High Reward', 'instruction': 'HIGH REWARD BLOCK\n\nYou can earn 10 points for each CORRECT response.\nIncorrect responses earn 0 points.\n\nPress SPACE to begin.'},
    
    {'type': 'reward', 'magnitude': 'low', 'correct_points': 2, 'incorrect_points': 0,
     'name': 'Low Reward', 'instruction': 'LOW REWARD BLOCK\n\nYou can earn 2 points for each CORRECT response.\nIncorrect responses earn 0 points.\n\nPress SPACE to begin.'},
    
    {'type': 'punishment', 'magnitude': 'high', 'correct_points': 0, 'incorrect_points': -10,
     'name': 'High Punishment', 'instruction': 'HIGH PUNISHMENT BLOCK\n\nYou will lose 10 points for each INCORRECT response.\nCorrect responses lose 0 points.\n\nPress SPACE to begin.'},
    
    {'type': 'punishment', 'magnitude': 'low', 'correct_points': 0, 'incorrect_points': -2,
     'name': 'Low Punishment', 'instruction': 'LOW PUNISHMENT BLOCK\n\nYou will lose 2 points for each INCORRECT response.\nCorrect responses lose 0 points.\n\nPress SPACE to begin.'}
]

# Randomize block order
random.shuffle(blocks)

# ============================================================================
# LOAD FACE IMAGES
# ============================================================================

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Text stimuli (initialize early for error messages)
instruction_stim = visual.TextStim(win, height=30, color='white', wrapWidth=900)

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

# Check if we have enough unique images (24 trials total)
total_trials = len(blocks) * 6  # 4 blocks × 6 trials = 24
if len(face_images) < total_trials:
    instruction_stim.text = f"ERROR: Not enough face images!\n\nFound: {len(face_images)} images\nNeeded: {total_trials} images (one per trial)\n\nPlease add more face images to:\n{face_folder}\n\nPress any key to exit."
    instruction_stim.draw()
    win.flip()
    event.waitKeys()
    core.quit()

# Shuffle and select unique images for each trial
random.shuffle(face_images)
selected_faces = face_images[:total_trials]

print(f"Using {len(selected_faces)} unique face images for the experiment")

# ============================================================================
# CREATE TRIALS WITH UNIQUE FACES
# ============================================================================

# Create trial list for each block: 6 Stroop trials per block
face_index = 0
for block in blocks:
    block['trials'] = []
    for trial_num in range(6):
        # Create congruent and incongruent trials
        word = random.choice(colors)
        ink_color = random.choice(colors)
        
        block['trials'].append({
            'word': word,
            'ink_color': ink_color,
            'congruent': word == ink_color,
            'correct_response': ink_color,
            'face_image': selected_faces[face_index]
        })
        face_index += 1
    
    # Randomize trial order within block
    random.shuffle(block['trials'])

# ============================================================================
# STIMULI PREPARATION
# ============================================================================

# Text stimuli
stroop_stim = visual.TextStim(win, height=60, font='Arial', bold=True, pos=(0, -150))
feedback_stim = visual.TextStim(win, height=40, color='white')
fixation = visual.TextStim(win, text='+', height=50, color='white')

# Face image stimulus - appears ABOVE the word during Stroop
face_stim = visual.ImageStim(win, size=[250, 333], pos=(0, 100))

# Confidence rating stimuli
confidence_prompt = visual.TextStim(win, text='How confident are you? (1=not at all, 7=very confident)', 
                                   height=25, color='white', pos=(0, -250))
confidence_scale = visual.TextStim(win, text='1    2    3    4    5    6    7', 
                                  height=30, color='white', pos=(0, -200))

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

# Store face-color associations for cued recall
face_color_pairs = []

# ============================================================================
# MAIN INSTRUCTIONS
# ============================================================================

instruction_text = """STROOP TASK

You will see color words presented in colored ink, along with a face image.

Your task: Press the key corresponding to the INK COLOR, not the word.

Keys:
R = Red
B = Blue
G = Green
Y = Yellow

You have 3 seconds to respond.

The experiment has 4 blocks with different point systems.
You will earn or lose points based on your performance.

IMPORTANT: Try to remember which face goes with which INK COLOR.
You will be tested on this later.

Press SPACE to begin."""

instruction_stim.text = instruction_text
instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# ============================================================================
# MAIN STROOP TASK - BLOCKED
# ============================================================================

total_score = 0
total_correct = 0
total_trials = 0
clock = core.Clock()

for block_num, block in enumerate(blocks):
    # Block instruction
    instruction_stim.text = block['instruction']
    instruction_stim.draw()
    win.flip()
    event.waitKeys(keyList=['space'])
    
    # Variables for block feedback
    block_correct = 0
    block_total = 0
    block_score_start = total_score
    
    for trial_num, trial in enumerate(block['trials']):
        # Add trial to experiment handler
        thisExp.addData('block_num', block_num + 1)
        thisExp.addData('block_name', block['name'])
        thisExp.addData('condition_type', block['type'])
        thisExp.addData('magnitude', block['magnitude'])
        thisExp.addData('trial_in_block', trial_num + 1)
        thisExp.addData('word', trial['word'])
        thisExp.addData('ink_color', trial['ink_color'])
        thisExp.addData('congruent', trial['congruent'])
        thisExp.addData('face_image', trial['face_image'])
        
        # Fixation (500ms)
        fixation.draw()
        win.flip()
        core.wait(0.5)
        
        # Present Stroop stimulus WITH face image on same screen
        face_stim.image = trial['face_image']
        stroop_stim.text = trial['word'].upper()
        stroop_stim.color = color_map[trial['ink_color']]
        
        face_stim.draw()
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
        
        # Update statistics
        block_total += 1
        total_trials += 1
        if correct:
            block_correct += 1
            total_correct += 1
        
        # Calculate points earned/lost
        if correct:
            points_change = block['correct_points']
        else:
            points_change = block['incorrect_points']
        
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
        
        # Blank interval before next trial (1 second)
        win.flip()
        core.wait(1.0)
        
        # Store face-color pair for cued recall (store the INK COLOR, not the word)
        face_color_pairs.append({
            'face_image': trial['face_image'],
            'ink_color': trial['ink_color'],
            'word': trial['word']
        })
        
        thisExp.nextEntry()
    
    # Block feedback
    block_accuracy = (block_correct / block_total * 100) if block_total > 0 else 0
    block_score_change = total_score - block_score_start
    
    block_feedback_text = f"""BLOCK {block_num + 1} COMPLETE

Block: {block['name']}
Accuracy: {block_correct}/{block_total} ({block_accuracy:.1f}%)
Points this block: {block_score_change:+d}
Total Score: {total_score}

Press SPACE to continue."""
    
    instruction_stim.text = block_feedback_text
    instruction_stim.draw()
    win.flip()
    event.waitKeys(keyList=['space'])

# ============================================================================
# CUED RECALL TASK
# ============================================================================

# Instructions for cued recall
instruction_stim.text = """MEMORY TEST

You will now see the faces again.

For each face, press the key for the INK COLOR that appeared with it.
(Same keys as before: R, B, G, Y)

Then rate your confidence from 1 to 7.

Press SPACE to begin."""

instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# Shuffle face-color pairs for recall
random.shuffle(face_color_pairs)

# Stimuli for recall
recall_prompt = visual.TextStim(win, text='What INK COLOR appeared with this face?', 
                               height=25, color='white', pos=(0, -200))

recall_data = []
key_to_color = {'r': 'red', 'b': 'blue', 'g': 'green', 'y': 'yellow'}

for pair in face_color_pairs:
    # Show face and prompt
    face_stim.image = pair['face_image']
    face_stim.pos = (0, 100)
    face_stim.draw()
    recall_prompt.draw()
    win.flip()
    
    # Collect color response
    keys = event.waitKeys(keyList=['r', 'b', 'g', 'y', 'escape'])
    if 'escape' in keys:
        core.quit()
    
    response_key = keys[0]
    response_color = key_to_color[response_key]
    recall_correct = response_color == pair['ink_color']
    
    # Show confidence rating scale
    face_stim.draw()
    confidence_prompt.draw()
    confidence_scale.draw()
    win.flip()
    
    # Collect confidence rating (1-7)
    conf_keys = event.waitKeys(keyList=['1', '2', '3', '4', '5', '6', '7', 'escape'])
    if 'escape' in conf_keys:
        core.quit()
    
    confidence = int(conf_keys[0])
    
    # Store recall data
    recall_data.append({
        'face': pair['face_image'],
        'correct_color': pair['ink_color'],
        'response_color': response_color,
        'correct': recall_correct,
        'confidence': confidence
    })
    
    # Record to experiment handler
    thisExp.addData('recall_face', pair['face_image'])
    thisExp.addData('recall_correct_color', pair['ink_color'])
    thisExp.addData('recall_word', pair['word'])
    thisExp.addData('recall_response_color', response_color)
    thisExp.addData('recall_correct', recall_correct)
    thisExp.addData('recall_confidence', confidence)
    thisExp.nextEntry()

# ============================================================================
# END OF EXPERIMENT - OVERALL FEEDBACK
# ============================================================================

# Calculate overall performance metrics
overall_accuracy = (total_correct / total_trials * 100) if total_trials > 0 else 0
total_recall = len(recall_data)
correct_recall = sum([1 for item in recall_data if item['correct']])
recall_accuracy = (correct_recall / total_recall * 100) if total_recall > 0 else 0
average_confidence = sum([item['confidence'] for item in recall_data]) / total_recall if total_recall > 0 else 0

# Calculate mean RT for correct responses
correct_rts = []
for entry in thisExp.entries:
    if entry.get('correct') == True and entry.get('rt') is not None:
        correct_rts.append(entry['rt'])

mean_rt = sum(correct_rts) / len(correct_rts) if correct_rts else 0

# Final comprehensive feedback
instruction_stim.text = f"""EXPERIMENT COMPLETE!

=== STROOP TASK PERFORMANCE ===
Overall Accuracy: {total_correct}/{total_trials} ({overall_accuracy:.1f}%)
Mean Response Time: {mean_rt:.2f} seconds
Final Score: {total_score} points

=== MEMORY TEST PERFORMANCE ===
Recall Accuracy: {correct_recall}/{total_recall} ({recall_accuracy:.1f}%)
Average Confidence: {average_confidence:.2f} / 7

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
