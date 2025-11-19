# ============================================================================
# Most up-to-date version
# ============================================================================


from psychopy import visual, core, event, data, gui
import random
import os
import glob

# Set working directory to script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# ============================================================================
# SETUP AND CONFIGURATION
# ============================================================================

# Create dialog for participant info
exp_info = {'participant': '', 'session': '001'}
dlg = gui.DlgFromDict(dictionary=exp_info, title='Face-House Stroop Task')
if not dlg.OK:
    core.quit()

# Create window
win = visual.Window(fullscr=True, color='gray', units='pix')

# ============================================================================
# LOADING RESOURCES (image files)
# ============================================================================

# script directory (local folder)
#script_dir = os.path.dirname(os.path.abspath(__file__))

# Text stimuli (initialize early for error messages)
instruction_stim = visual.TextStim(win, height=30, color='black', wrapWidth=900)

# Load face images (local folder)
#faces_female_folder = '/Users/jasminbrummer/StroopMemory/resources/Stimuli/faces/female'
#faces_male_folder = '/Users/jasminbrummer/StroopMemory/resources/Stimuli/faces/male'
#houses_folder = '/Users/jasminbrummer/StroopMemory/resources/Stimuli/scenes/buildings'

script_dir = os.path.dirname(os.path.abspath(__file__))

faces_female_folder = os.path.join(script_dir, 'resources/Stimuli/faces/female')
faces_male_folder = os.path.join(script_dir, 'resources/Stimuli/faces/male')
houses_folder = os.path.join(script_dir, 'resources/Stimuli/scenes/buildings')



print(f"Loading images...")

# Get all jpg files using glob
faces_female = glob.glob(os.path.join(faces_female_folder, '*.jpg'))
faces_male = glob.glob(os.path.join(faces_male_folder, '*.jpg'))
houses = glob.glob(os.path.join(houses_folder, '*.jpg'))

# Combine all faces
all_faces = faces_female + faces_male

print(f"Found {len(faces_female)} female faces")
print(f"Found {len(faces_male)} male faces")
print(f"Found {len(all_faces)} total faces")
print(f"Found {len(houses)} houses")

# Check if we have enough images (32 faces + 32 houses for task = 64 images each type)
if len(all_faces) < 64:
    instruction_stim.text = f"ERROR: Not enough face images!\n\nFound: {len(all_faces)} faces\nNeeded: at least 64 faces\n\nPress any key to exit."
    instruction_stim.draw()
    win.flip()
    event.waitKeys()
    core.quit()

if len(houses) < 64:
    instruction_stim.text = f"ERROR: Not enough house images!\n\nFound: {len(houses)} houses\nNeeded: at least 64 houses\n\nPress any key to exit."
    instruction_stim.draw()
    win.flip()
    event.waitKeys()
    core.quit()

# Shuffle and select unique images
random.shuffle(all_faces)
random.shuffle(houses)

# 32 faces + 32 houses for the stroop task (64 trials total)
task_faces = all_faces[:32]
task_houses = houses[:32]

# 32 faces + 32 houses as distractors during the recognition task 
distractor_faces = all_faces[32:64]
distractor_houses = houses[32:64]

# Stroop Practice pool
pr_pool_size = 10
practice_faces = all_faces[64:64+pr_pool_size] if len(all_faces) >= 64+pr_pool_size else all_faces[:10]
practice_houses = houses[64:64+pr_pool_size] if len(houses) >= 64+pr_pool_size else houses[:10]

print(f"Using {len(task_faces)} faces and {len(task_houses)} houses for main task")
print(f"Using {len(distractor_faces)} faces and {len(distractor_houses)} houses as distractors")
print(f"Practice pool: {len(practice_faces)} faces and {len(practice_houses)} houses")

# ============================================================================
# EXPERIMENTAL DESIGN - PURE BLOCKS
# ============================================================================

# 2 stake levels: High stakes vs Low stakes
conditions = [
    {
        'name': 'High Stakes',
        'type': 'high',
        'base_correct_points': 1.00,  # $1.00 reward for correct + fast
        'incorrect_points': -1.00,     # -$1.00 for incorrect
        'cue_text': ' HIGH STAKES BLOCK ️\n\nFast & Correct: +$1.00\nSlow or Incorrect: -$1.00\n\nRespond as quickly and accurately as possible!\n\nPress SPACE when ready'
    },
    {
        'name': 'Low Stakes',
        'type': 'low',
        'base_correct_points': 0.10,  # $0.10 reward for correct + fast
        'incorrect_points': -0.10,     # -$0.10 for incorrect
        'cue_text': 'LOW STAKES BLOCK\n\nFast & Correct: +$0.10\nSlow or Incorrect: -$0.10\n\nRespond as quickly and accurately as possible!\n\nPress SPACE when ready'
    }
]

# Create 8 pure mini-blocks: 4 high stakes + 4 low stakes
# Each block has 8 trials (4 congruent + 4 incongruent)
mini_blocks = []
face_idx = 0
house_idx = 0

# Create 4 HIGH STAKES blocks
for block_i in range(4):
    block_trials = []
    condition = conditions[0]  # High stakes
    
    # 4 congruent trials (2 face + 2 house)
    for i in range(2):
        # Face congruent
        block_trials.append({
            **condition,
            'image': task_faces[face_idx],
            'image_type': 'face',
            'word': 'FACE',
            'congruency': 'congruent',
            'correct_response': 'f'
        })
        face_idx += 1
        
        # House congruent
        block_trials.append({
            **condition,
            'image': task_houses[house_idx],
            'image_type': 'house',
            'word': 'HOUSE',
            'congruency': 'congruent',
            'correct_response': 'h'
        })
        house_idx += 1
    
    # 4 incongruent trials (2 face + 2 house)
    for i in range(2):
        # Face incongruent (word = HOUSE)
        block_trials.append({
            **condition,
            'image': task_faces[face_idx],
            'image_type': 'face',
            'word': 'HOUSE',
            'congruency': 'incongruent',
            'correct_response': 'f'
        })
        face_idx += 1
        
        # House incongruent (word = FACE)
        block_trials.append({
            **condition,
            'image': task_houses[house_idx],
            'image_type': 'house',
            'word': 'FACE',
            'congruency': 'incongruent',
            'correct_response': 'h'
        })
        house_idx += 1
    
    # Randomize trial order within block
    random.shuffle(block_trials)
    mini_blocks.append(block_trials)

# Create 4 LOW STAKES blocks
for block_i in range(4):
    block_trials = []
    condition = conditions[1]  # Low stakes
    
    # 4 congruent trials (2 face + 2 house)
    for i in range(2):
        # Face congruent
        block_trials.append({
            **condition,
            'image': task_faces[face_idx],
            'image_type': 'face',
            'word': 'FACE',
            'congruency': 'congruent',
            'correct_response': 'f'
        })
        face_idx += 1
        
        # House congruent
        block_trials.append({
            **condition,
            'image': task_houses[house_idx],
            'image_type': 'house',
            'word': 'HOUSE',
            'congruency': 'congruent',
            'correct_response': 'h'
        })
        house_idx += 1
    
    # 4 incongruent trials (2 face + 2 house)
    for i in range(2):
        # Face incongruent (word = HOUSE)
        block_trials.append({
            **condition,
            'image': task_faces[face_idx],
            'image_type': 'face',
            'word': 'HOUSE',
            'congruency': 'incongruent',
            'correct_response': 'f'
        })
        face_idx += 1
        
        # House incongruent (word = FACE)
        block_trials.append({
            **condition,
            'image': task_houses[house_idx],
            'image_type': 'house',
            'word': 'FACE',
            'congruency': 'incongruent',
            'correct_response': 'h'
        })
        house_idx += 1
    
    # Randomize trial order within block
    random.shuffle(block_trials)
    mini_blocks.append(block_trials)

# Randomize block order
random.shuffle(mini_blocks)

print(f"Created {len(mini_blocks)} pure mini-blocks (4 high + 4 low) with {sum(len(b) for b in mini_blocks)} total trials")

# ============================================================================
# STIMULI PREPARATION
# ============================================================================

# Block cue text (shown at start of each block) - with background
block_cue = visual.TextStim(win, height=50, color='white', wrapWidth=900, bold=True)
block_cue_background = visual.Rect(win, width=1200, height=500, fillColor=None, 
                                   lineColor='black', lineWidth=3)

# Image stimulus
image_stim = visual.ImageStim(win, size=[400, 400], pos=(0, 0))

# Word overlay (centered on image)
word_overlay = visual.TextStim(win, height=80, color='red', pos=(0, 0), bold=True)

# Fixation
fixation = visual.TextStim(win, text='+', height=50, color='black')

# Feedback for blocks
block_feedback_stim = visual.TextStim(win, height=35, color='black', wrapWidth=800)

# Current score display (lower right corner) - LARGER and more visible for testing
score_display = visual.TextStim(win, height=40, color='darkblue', pos=(350, -300), 
                                alignText='right', bold=True)

# Practice progress indicator
practice_progress = visual.TextStim(win, height=25, color='darkgreen', pos=(0, 350), 
                                   alignText='center', bold=True)

# Recognition test stimuli
recognition_prompt = visual.TextStim(win, text='Did you see this image in the task?\n\nPress O for OLD (yes) or N for NEW (no)', 
                                    height=25, color='black', pos=(0, -250))

# Confidence rating
confidence_prompt = visual.TextStim(win, text='How confident are you? (1=not at all, 7=very confident)', 
                                   height=25, color='black', pos=(0, -250))
confidence_scale = visual.TextStim(win, text='1    2    3    4    5    6    7', 
                                  height=30, color='black', pos=(0, -200))

# Fast-forward indicator
fastforward_text = visual.TextStim(win, text='[FAST FORWARD MODE]', 
                                   height=20, color='red', pos=(-450, -350))

# ============================================================================
# DATA STORAGE
# ============================================================================

data_folder = os.path.join(script_dir, 'data')
if not os.path.exists(data_folder):
    os.makedirs(data_folder)

filename = os.path.join(data_folder, f"{exp_info['participant']}_{exp_info['session']}_face_house_stroop")

thisExp = data.ExperimentHandler(
    name='Face_House_Stroop_Task',
    extraInfo=exp_info,
    dataFileName=filename
)

# ============================================================================
# HELPER FUNCTION: CALCULATE POINTS BASED ON RT
# ============================================================================

def calculate_points(correct, rt, condition):
    """Calculate points based on accuracy and response time with 750ms deadline"""
    if correct:
        if rt < 0.75:
            return condition['base_correct_points']  # Full reward if fast enough
        else:
            return 0  # No reward if too slow
    else:
        return condition['incorrect_points']  # Loss for incorrect

# ============================================================================
# MAIN INSTRUCTIONS
# ============================================================================

instruction_text = """FACE-HOUSE CATEGORIZATION TASK

You will see images of FACES or HOUSES with words overlaid.

Your task: Categorize the IMAGE (ignore the word)
Press F = FACE
Press H = HOUSE

Respond as QUICKLY and ACCURATELY as possible.

You will first complete a PRACTICE session.
Practice continues until you get 5 trials correct in a row.

TESTING TIP: Press 'Q' to fast-forward.

Press SPACE to begin practice."""

instruction_stim.text = instruction_text
instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# ============================================================================
# PRACTICE PHASE
# ============================================================================

print("\n=== STARTING PRACTICE PHASE ===")

consecutive_correct = 0
practice_trial_num = 0
clock = core.Clock()
fast_forward = False

# Create practice trial pool (NO NEUTRAL TRIALS)
practice_trial_pool = []
for i in range(100):
    if i % 2 == 0:
        # Face trial
        if i % 4 == 0:
            word = 'FACE'
            congruency = 'congruent'
        else:
            word = 'HOUSE'
            congruency = 'incongruent'
        
        practice_trial_pool.append({
            'image': practice_faces[i % len(practice_faces)],
            'image_type': 'face',
            'word': word,
            'congruency': congruency,
            'correct_response': 'f'
        })
    else:
        # House trial
        if i % 4 == 1:
            word = 'HOUSE'
            congruency = 'congruent'
        else:
            word = 'FACE'
            congruency = 'incongruent'
        
        practice_trial_pool.append({
            'image': practice_houses[i % len(practice_houses)],
            'image_type': 'house',
            'word': word,
            'congruency': congruency,
            'correct_response': 'h'
        })

random.shuffle(practice_trial_pool)

while consecutive_correct < 5:
    trial = practice_trial_pool[practice_trial_num % len(practice_trial_pool)]
    practice_trial_num += 1
    
    # Check for fast-forward toggle
    if event.getKeys(keyList=['q']):
        fast_forward = not fast_forward
        if fast_forward:
            print("FAST FORWARD MODE: ON")
        else:
            print("FAST FORWARD MODE: OFF")
    
    # Show practice progress
    practice_progress.text = f"PRACTICE - Need {5 - consecutive_correct} more correct in a row"
    
    # Fixation
    fixation.draw()
    practice_progress.draw()
    if fast_forward:
        fastforward_text.draw()
    win.flip()
    core.wait(0.1 if fast_forward else 0.5)
    
    # Present stimulus for fixed 2 seconds
    image_stim.image = trial['image']
    word_overlay.text = trial['word']
    
    practice_stimulus_clock = core.Clock()
    response_key = None
    rt = None
    
    # Display loop - max 2 seconds
    while practice_stimulus_clock.getTime() < 2.0:
        image_stim.draw()
        
        # Only draw word if no response yet
        if response_key is None:
            word_overlay.draw()
        
        practice_progress.draw()
        if fast_forward:
            fastforward_text.draw()
        win.flip()
        
        # Check for response
        keys = event.getKeys(keyList=['f', 'h', 'q', 'escape'], timeStamped=practice_stimulus_clock)
        
        if keys:
            for key, timestamp in keys:
                if key == 'escape':
                    core.quit()
                elif key == 'q':
                    fast_forward = not fast_forward
                    if fast_forward:
                        print("FAST FORWARD MODE: ON")
                    else:
                        print("FAST FORWARD MODE: OFF")
                elif key in ['f', 'h'] and response_key is None:  # Only register first response
                    response_key = key
                    rt = timestamp
        
        core.wait(0.01)
    
    # If no response was made
    if response_key is None:
        rt = 2.0
    
    # Check accuracy
    correct = (response_key == trial['correct_response']) if response_key is not None else False
    
    if correct:
        consecutive_correct += 1
        feedback_text = f"Correct! ({consecutive_correct}/5)"
        feedback_color = 'darkgreen'
    else:
        consecutive_correct = 0  # Reset counter
        feedback_text = "Incorrect - Try again!"
        feedback_color = 'darkred'
    
    # Show feedback
    block_feedback_stim.text = feedback_text
    block_feedback_stim.color = feedback_color
    block_feedback_stim.draw()
    practice_progress.draw()
    if fast_forward:
        fastforward_text.draw()
    win.flip()
    core.wait(0.2 if fast_forward else 1.0)
    
    # Brief blank
    if fast_forward:
        fastforward_text.draw()
    win.flip()
    core.wait(0.1 if fast_forward else 0.3)

# Practice complete message
instruction_stim.text = f"""PRACTICE COMPLETE!

You completed {practice_trial_num} practice trials.

Now you will begin the main task with points.
Remember: respond quickly for bonus points!

Press SPACE to begin the main task."""

instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# ============================================================================
# MAIN TASK - PURE BLOCKED
# ============================================================================

print("\n=== STARTING MAIN TASK ===")

total_score = 0
total_correct = 0
total_trials = 0
clock = core.Clock()
fast_forward = False

for block_num, block_trials in enumerate(mini_blocks):
    # Track block-specific stats
    block_correct = 0
    block_total = 0
    block_score_start = total_score
    block_score = 0.0  # Track score within this block only
    
    # SHOW BLOCK CUE WITH COLORED BACKGROUND AND 4-SECOND MINIMUM
    block_cue.text = block_trials[0]['cue_text']
    
    # Set background color based on stake type
    if block_trials[0]['type'] == 'high':
        block_cue_background.fillColor = [1, 0.2, 0.2]  # Red for high stakes
        block_cue.color = 'white'
    else:
        block_cue_background.fillColor = [0.2, 0.8, 0.2]  # Green for low stakes
        block_cue.color = 'white'
    
    # Show cue with background for minimum 4 seconds
    cue_clock = core.Clock()
    space_pressed = False
    
    while cue_clock.getTime() < 4.0:
        block_cue_background.draw()
        block_cue.draw()
        win.flip()
        
        # Check for space key but don't act on it until 4 seconds have passed
        if event.getKeys(keyList=['space']):
            space_pressed = True
        core.wait(0.05)
    
    # After 4 seconds, allow advancing with space if not already pressed
    if not space_pressed:
        block_cue_background.draw()
        block_cue.draw()
        score_display.text = f"Block Score: ${block_score:.2f}"
        score_display.draw()
        win.flip()
        event.waitKeys(keyList=['space'])
    
    # Run trials in this block
    for trial_in_block, trial in enumerate(block_trials):
        # Check for fast-forward toggle
        if event.getKeys(keyList=['q']):
            fast_forward = not fast_forward
            if fast_forward:
                print("FAST FORWARD MODE: ON")
            else:
                print("FAST FORWARD MODE: OFF")
        
        # Fixation
        fixation.draw()
        score_display.text = f"Block Score: ${block_score:.2f}"
        score_display.draw()
        if fast_forward:
            fastforward_text.draw()
        win.flip()
        core.wait(0.1 if fast_forward else 0.5)
        
        # Present stimulus - image and word for fixed 2 seconds
        image_stim.image = trial['image']
        word_overlay.text = trial['word']
        
        stimulus_clock = core.Clock()
        response_key = None
        rt = None
        
        # Display loop - max 2 seconds
        while stimulus_clock.getTime() < 2.0:
            image_stim.draw()
            
            # Only draw word if no response yet
            if response_key is None:
                word_overlay.draw()
            
            score_display.text = f"Block Score: ${block_score:.2f}"
            score_display.draw()
            if fast_forward:
                fastforward_text.draw()
            win.flip()
            
            # Check for response
            keys = event.getKeys(keyList=['f', 'h', 'q', 'escape'], timeStamped=stimulus_clock)
            
            if keys:
                for key, timestamp in keys:
                    if key == 'escape':
                        core.quit()
                    elif key == 'q':
                        fast_forward = not fast_forward
                        if fast_forward:
                            print("FAST FORWARD MODE: ON")
                        else:
                            print("FAST FORWARD MODE: OFF")
                    elif key in ['f', 'h'] and response_key is None:  # Only register first response
                        response_key = key
                        rt = timestamp
                        # Word will disappear on next loop iteration
            
            core.wait(0.01)  # Brief wait to avoid CPU spinning
        
        # If no response was made, use RT of 2.0 seconds (timeout)
        if response_key is None:
            rt = 2.0
        
        # Determine accuracy
        correct = (response_key == trial['correct_response']) if response_key is not None else False
        
        # Calculate points based on accuracy and RT
        points_change = calculate_points(correct, rt, trial)
        
        # Update statistics
        total_trials += 1
        block_total += 1
        if correct:
            total_correct += 1
            block_correct += 1
        
        # Update both total and block scores
        total_score += points_change
        block_score += points_change
        
        # Store data
        thisExp.addData('block_num', block_num + 1)
        thisExp.addData('trial_in_block', trial_in_block + 1)
        thisExp.addData('trial_num', total_trials)
        thisExp.addData('stake_type', trial['type'])
        thisExp.addData('stake_name', trial['name'])
        thisExp.addData('image', trial['image'])
        thisExp.addData('image_type', trial['image_type'])
        thisExp.addData('word', trial['word'])
        thisExp.addData('congruency', trial['congruency'])
        thisExp.addData('correct_response', trial['correct_response'])
        thisExp.addData('response_key', response_key)
        thisExp.addData('rt', rt)
        thisExp.addData('correct', correct)
        thisExp.addData('points_change', points_change)
        thisExp.addData('block_score', block_score)
        thisExp.addData('total_score', total_score)
        
        # SHORT BLANK WITH UPDATED BLOCK SCORE
        score_display.text = f"Block Score: ${block_score:.2f}"
        score_display.draw()
        if fast_forward:
            fastforward_text.draw()
        win.flip()
        core.wait(0.1 if fast_forward else 0.2)
        
        thisExp.nextEntry()
    
    # BLOCK FEEDBACK - shown at end of each block
    block_accuracy = (block_correct / block_total * 100) if block_total > 0 else 0
    
    block_feedback_text = f"""BLOCK {block_num + 1} of {len(mini_blocks)} COMPLETE

Block Type: {block_trials[0]['name']}
Accuracy: {block_correct}/{block_total} ({block_accuracy:.1f}%)
Block Earnings: ${block_score:.2f}
Total Earnings: ${total_score:.2f}

Press SPACE to continue."""
    
    block_feedback_stim.text = block_feedback_text
    block_feedback_stim.color = 'black'
    block_feedback_stim.draw()
    score_display.text = f"Block Score: ${block_score:.2f}"
    score_display.draw()
    win.flip()
    event.waitKeys(keyList=['space'])

# ============================================================================
# RECOGNITION MEMORY TEST
# ============================================================================

fast_forward = False

# Instructions
instruction_stim.text = """RECOGNITION MEMORY TEST

You will now see images one at a time.

Some images you SAW during the task (OLD).
Some images you DID NOT SEE (NEW).

For each image:
1. Press O if you saw it before (OLD)
2. Press N if you did not see it (NEW)
3. Rate your confidence from 1 to 7

You need to respond correctly to at least 50% of the trials in order to receive your bonus.

Press SPACE to begin."""

instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# Prepare recognition test trials
recognition_trials = []

# Add old items (all task images)
for block in mini_blocks:
    for trial in block:
        recognition_trials.append({
            'image': trial['image'],
            'image_type': trial['image_type'],
            'status': 'old'
        })

# Add new items (distractors)
for img in distractor_faces:
    recognition_trials.append({
        'image': img,
        'image_type': 'face',
        'status': 'new'
    })

for img in distractor_houses:
    recognition_trials.append({
        'image': img,
        'image_type': 'house',
        'status': 'new'
    })

# Randomize order
random.shuffle(recognition_trials)

print(f"Recognition test: {len(recognition_trials)} trials")

recognition_data = []

for recog_trial in recognition_trials:
    # Show image
    image_stim.image = recog_trial['image']
    image_stim.draw()
    recognition_prompt.draw()
    win.flip()
    
    # Collect old/new response
    keys = event.waitKeys(keyList=['o', 'n', 'escape'])
    if 'escape' in keys:
        core.quit()
    
    response = 'old' if keys[0] == 'o' else 'new'
    recognition_correct = (response == recog_trial['status'])
    
    # Confidence rating
    image_stim.draw()
    confidence_prompt.draw()
    confidence_scale.draw()
    win.flip()
    
    conf_keys = event.waitKeys(keyList=['1', '2', '3', '4', '5', '6', '7', 'escape'])
    if 'escape' in conf_keys:
        core.quit()
    
    confidence = int(conf_keys[0])
    
    # Store data
    recognition_data.append({
        'image': recog_trial['image'],
        'image_type': recog_trial['image_type'],
        'status': recog_trial['status'],
        'response': response,
        'correct': recognition_correct,
        'confidence': confidence
    })
    
    # Save to experiment
    thisExp.addData('recog_image', recog_trial['image'])
    thisExp.addData('recog_image_type', recog_trial['image_type'])
    thisExp.addData('recog_status', recog_trial['status'])
    thisExp.addData('recog_response', response)
    thisExp.addData('recog_correct', recognition_correct)
    thisExp.addData('recog_confidence', confidence)
    thisExp.nextEntry()

# ============================================================================
# FINAL FEEDBACK
# ============================================================================

# Calculate metrics
overall_accuracy = (total_correct / total_trials * 100) if total_trials > 0 else 0
total_recog = len(recognition_data)
correct_recog = sum([1 for item in recognition_data if item['correct']])
recog_accuracy = (correct_recog / total_recog * 100) if total_recog > 0 else 0
average_confidence = sum([item['confidence'] for item in recognition_data]) / total_recog if total_recog > 0 else 0

# Calculate mean RT
correct_rts = []
for entry in thisExp.entries:
    if entry.get('correct') == True and entry.get('rt') is not None:
        correct_rts.append(entry['rt'])

mean_rt = sum(correct_rts) / len(correct_rts) if correct_rts else 0

# Final feedback
instruction_stim.text = f"""EXPERIMENT COMPLETE!

=== FACE-HOUSE TASK PERFORMANCE ===
Overall Accuracy: {total_correct}/{total_trials} ({overall_accuracy:.1f}%)
Mean Response Time: {mean_rt:.3f} seconds
(Deadline for reward: 0.750 seconds)

=== EARNINGS ===
Total Earnings: ${total_score:.2f}

=== RECOGNITION MEMORY PERFORMANCE ===
Recognition Accuracy: {correct_recog}/{total_recog} ({recog_accuracy:.1f}%)
Average Confidence: {average_confidence:.2f} / 7

Thank you for participating!

Press SPACE to exit."""

instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# Save and close
thisExp.saveAsWideText(filename + '.csv')
thisExp.saveAsPickle(filename)
thisExp.abort()

win.close()
core.quit()