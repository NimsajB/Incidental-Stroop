# ============================================================================
# FACE-BUILDING STROOP TASK WITH INCENTIVE MANIPULATION
# Updated version with: buildings, F/J keys, counterbalancing,
# separated reward/penalty conditions, increased trials, random old item selection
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
dlg = gui.DlgFromDict(dictionary=exp_info, title='Face-Building Stroop Task')
if not dlg.OK:
    core.quit()

# Randomly assign key mapping for counterbalancing
# Each participant gets a random assignment of F/J to FACE/BUILDING
random_assignment = random.choice([True, False])

if random_assignment:
    face_key = 'f'
    building_key = 'j'
    key_assignment = "F = FACE, J = BUILDING"
    counterbalance_condition = 'A'
else:
    face_key = 'j'
    building_key = 'f'
    key_assignment = "F = BUILDING, J = FACE"
    counterbalance_condition = 'B'

print(f"Participant {exp_info['participant']}: {key_assignment} (Condition {counterbalance_condition})")

# Create window
win = visual.Window(fullscr=True, color='gray', units='pix')

# ============================================================================
# LOAD RESOURCES
# ============================================================================

script_dir = os.path.dirname(os.path.abspath(__file__))

# Text stimuli (initialize early for error messages)
instruction_stim = visual.TextStim(win, height=30, color='black', wrapWidth=900)

# Load face and building images
faces_female_folder = os.path.join(script_dir, 'resources/Stimuli/faces/female')
faces_male_folder = os.path.join(script_dir, 'resources/Stimuli/faces/male')
buildings_folder = os.path.join(script_dir, 'resources/Stimuli/scenes/buildings')

print(f"Loading images...")

# Get all jpg files using glob
faces_female = glob.glob(os.path.join(faces_female_folder, '*.jpg'))
faces_male = glob.glob(os.path.join(faces_male_folder, '*.jpg'))
buildings = glob.glob(os.path.join(buildings_folder, '*.jpg'))

# Combine all faces
all_faces = faces_female + faces_male

print(f"Found {len(faces_female)} female faces")
print(f"Found {len(faces_male)} male faces")
print(f"Found {len(all_faces)} total faces")
print(f"Found {len(buildings)} buildings")

# Check if we have enough images (need 120+ total: 40 task + 40 selected old + 20 practice per type)
if len(all_faces) < 120:
    instruction_stim.text = f"ERROR: Not enough face images!\n\nFound: {len(all_faces)} faces\nNeeded: at least 120 faces\n\nPress any key to exit."
    instruction_stim.draw()
    win.flip()
    event.waitKeys()
    core.quit()

if len(buildings) < 120:
    instruction_stim.text = f"ERROR: Not enough building images!\n\nFound: {len(buildings)} buildings\nNeeded: at least 120 buildings\n\nPress any key to exit."
    instruction_stim.draw()
    win.flip()
    event.waitKeys()
    core.quit()

# Shuffle and select unique images
random.shuffle(all_faces)
random.shuffle(buildings)

# 40 faces + 40 buildings for main task (80 trials total)
task_faces = all_faces[:40]
task_buildings = buildings[:40]

# Random selection of HALF of main task items as old items for recognition
num_old_items = 20  # 20 faces + 20 buildings = 40 old items
old_face_indices = sorted(random.sample(range(40), num_old_items))
old_building_indices = sorted(random.sample(range(40), num_old_items))

selected_old_faces = [task_faces[i] for i in old_face_indices]
selected_old_buildings = [task_buildings[i] for i in old_building_indices]

# 40 new faces + 40 new buildings as distractors (matching number of old items)
distractor_faces = all_faces[40:80]
distractor_buildings = buildings[40:80]

# Large practice pool (avoid repetition) - at least 20 per type
practice_faces = all_faces[80:100] if len(all_faces) >= 100 else all_faces[80:]
practice_buildings = buildings[80:100] if len(buildings) >= 100 else buildings[80:]

print(f"Using {len(task_faces)} faces and {len(task_buildings)} buildings for main task")
print(f"Old items in recognition: {len(selected_old_faces)} faces and {len(selected_old_buildings)} buildings")
print(f"New distractors: {len(distractor_faces)} faces and {len(distractor_buildings)} buildings")
print(f"Practice pool: {len(practice_faces)} faces and {len(practice_buildings)} buildings")

# ============================================================================
# EXPERIMENTAL DESIGN - SEPARATED VALENCE & MAGNITUDE
# ============================================================================

# Now: High Reward vs High Penalty (separates valence from magnitude)
conditions = [
    {
        'name': 'High Reward',
        'type': 'reward',
        'base_correct_points': 1.00,   # $1.00 reward for correct + fast
        'incorrect_points': -0.10,      # -$0.10 penalty for incorrect
        'cue_text': '🎁 HIGH REWARD BLOCK 🎁\n\nFast & Correct: +$1.00\nIncorrect: -$0.10\n\nRespond as quickly and accurately as possible!\n\nPress SPACE when ready'
    },
    {
        'name': 'High Penalty',
        'type': 'penalty',
        'base_correct_points': 0.10,   # $0.10 reward for correct + fast
        'incorrect_points': -1.00,      # -$1.00 penalty for incorrect
        'cue_text': '⚠️ HIGH PENALTY BLOCK ⚠️\n\nFast & Correct: +$0.10\nIncorrect: -$1.00\n\nRespond as quickly and accurately as possible!\n\nPress SPACE when ready'
    }
]

# Create 10 pure mini-blocks: 5 high reward + 5 high penalty
# Each block has 8 trials (2 face-congruent + 2 face-incongruent + 2 building-congruent + 2 building-incongruent)
mini_blocks = []
face_idx = 0
building_idx = 0

# Create 5 HIGH REWARD blocks
for block_i in range(5):
    block_trials = []
    condition = conditions[0]  # High reward
    
    # 2 face congruent trials
    for i in range(2):
        block_trials.append({
            **condition,
            'image': task_faces[face_idx],
            'image_type': 'face',
            'word': 'FACE',
            'congruency': 'congruent',
            'correct_response': face_key
        })
        face_idx += 1
    
    # 2 building congruent trials
    for i in range(2):
        block_trials.append({
            **condition,
            'image': task_buildings[building_idx],
            'image_type': 'building',
            'word': 'BUILDING',
            'congruency': 'congruent',
            'correct_response': building_key
        })
        building_idx += 1
    
    # 2 face incongruent trials (word = BUILDING)
    for i in range(2):
        block_trials.append({
            **condition,
            'image': task_faces[face_idx],
            'image_type': 'face',
            'word': 'BUILDING',
            'congruency': 'incongruent',
            'correct_response': face_key
        })
        face_idx += 1
    
    # 2 building incongruent trials (word = FACE)
    for i in range(2):
        block_trials.append({
            **condition,
            'image': task_buildings[building_idx],
            'image_type': 'building',
            'word': 'FACE',
            'congruency': 'incongruent',
            'correct_response': building_key
        })
        building_idx += 1
    
    # Randomize trial order within block
    random.shuffle(block_trials)
    mini_blocks.append(block_trials)

# Create 5 HIGH PENALTY blocks
for block_i in range(5):
    block_trials = []
    condition = conditions[1]  # High penalty
    
    # 2 face congruent trials
    for i in range(2):
        block_trials.append({
            **condition,
            'image': task_faces[face_idx],
            'image_type': 'face',
            'word': 'FACE',
            'congruency': 'congruent',
            'correct_response': face_key
        })
        face_idx += 1
    
    # 2 building congruent trials
    for i in range(2):
        block_trials.append({
            **condition,
            'image': task_buildings[building_idx],
            'image_type': 'building',
            'word': 'BUILDING',
            'congruency': 'congruent',
            'correct_response': building_key
        })
        building_idx += 1
    
    # 2 face incongruent trials (word = BUILDING)
    for i in range(2):
        block_trials.append({
            **condition,
            'image': task_faces[face_idx],
            'image_type': 'face',
            'word': 'BUILDING',
            'congruency': 'incongruent',
            'correct_response': face_key
        })
        face_idx += 1
    
    # 2 building incongruent trials (word = FACE)
    for i in range(2):
        block_trials.append({
            **condition,
            'image': task_buildings[building_idx],
            'image_type': 'building',
            'word': 'FACE',
            'congruency': 'incongruent',
            'correct_response': building_key
        })
        building_idx += 1
    
    # Randomize trial order within block
    random.shuffle(block_trials)
    mini_blocks.append(block_trials)

# Randomize block order
random.shuffle(mini_blocks)

print(f"Created {len(mini_blocks)} pure mini-blocks (5 reward + 5 penalty) with {sum(len(b) for b in mini_blocks)} total trials")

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

# Current score display (lower right corner)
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

filename = os.path.join(data_folder, f"{exp_info['participant']}_{exp_info['session']}_face_building_stroop")

thisExp = data.ExperimentHandler(
    name='Face_Building_Stroop_Task',
    extraInfo=exp_info,
    dataFileName=filename
)

# Store counterbalancing info
thisExp.addData('key_assignment', key_assignment)
thisExp.addData('counterbalance_condition', counterbalance_condition)
thisExp.addData('face_key', face_key)
thisExp.addData('building_key', building_key)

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
        return condition['incorrect_points']  # Penalty for incorrect

# ============================================================================
# MAIN INSTRUCTIONS
# ============================================================================

instruction_text = f"""FACE-BUILDING CATEGORIZATION TASK

You will see images of FACES or BUILDINGS with words overlaid.

Your task: Categorize the IMAGE (ignore the word)
{key_assignment}

Respond as QUICKLY and ACCURATELY as possible.

PRACTICE:
First, you will learn the key mapping (5 correct in a row).
Then, you will practice with words overlaid (5 correct in a row).

TESTING TIP: Press 'Q' to fast-forward.

Press SPACE to begin practice."""

instruction_stim.text = instruction_text
instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# ============================================================================
# BASIC MAPPING PRACTICE PHASE (No words - just images)
# ============================================================================

print("\n=== STARTING BASIC MAPPING PRACTICE ===")

instruction_stim.text = f"""LEARNING YOUR KEY MAPPING

You will now see FACES or BUILDINGS.
Simply press the correct key for each image.

Your keys: {key_assignment}

Get 5 in a row correct to move on.

Press SPACE to begin."""

instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

consecutive_correct = 0
mapping_trial_num = 0
fast_forward = False

# Create mapping practice trial pool (faces and buildings, no words)
mapping_trial_pool = []
for i in range(100):
    if i % 2 == 0:
        # Face trial
        mapping_trial_pool.append({
            'image': practice_faces[i % len(practice_faces)],
            'image_type': 'face',
            'correct_response': face_key
        })
    else:
        # Building trial
        mapping_trial_pool.append({
            'image': practice_buildings[i % len(practice_buildings)],
            'image_type': 'building',
            'correct_response': building_key
        })

random.shuffle(mapping_trial_pool)

while consecutive_correct < 5:
    trial = mapping_trial_pool[mapping_trial_num % len(mapping_trial_pool)]
    mapping_trial_num += 1
    
    # Check for fast-forward toggle
    if event.getKeys(keyList=['q']):
        fast_forward = not fast_forward
        if fast_forward:
            print("FAST FORWARD MODE: ON")
        else:
            print("FAST FORWARD MODE: OFF")
    
    # Show progress
    practice_progress.text = f"KEY MAPPING PRACTICE - Need {5 - consecutive_correct} more correct in a row"
    
    # Fixation
    fixation.draw()
    practice_progress.draw()
    if fast_forward:
        fastforward_text.draw()
    win.flip()
    core.wait(0.1 if fast_forward else 0.5)
    
    # Present image ONLY (no word overlay)
    image_stim.image = trial['image']
    
    mapping_stimulus_clock = core.Clock()
    response_key = None
    rt = None
    
    # Display loop - max 2 seconds
    while mapping_stimulus_clock.getTime() < 2.0:
        image_stim.draw()
        practice_progress.draw()
        if fast_forward:
            fastforward_text.draw()
        win.flip()
        
        # Check for response
        keys = event.getKeys(keyList=['f', 'j', 'q', 'escape'], timeStamped=mapping_stimulus_clock)
        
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
                elif key in ['f', 'j'] and response_key is None:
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

# Mapping practice complete
instruction_stim.text = f"""KEY MAPPING LEARNED!

You completed {mapping_trial_num} mapping practice trials.

Now you will practice with WORDS overlaid on the images.
Remember: categorize the IMAGE, ignore the WORD.

Practice continues until you get 5 correct in a row.

Press SPACE to continue."""

instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# ============================================================================
# MAIN STROOP PRACTICE PHASE (With words)
# ============================================================================

print("\n=== STARTING STROOP PRACTICE PHASE ===")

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
            word = 'BUILDING'
            congruency = 'incongruent'
        
        practice_trial_pool.append({
            'image': practice_faces[i % len(practice_faces)],
            'image_type': 'face',
            'word': word,
            'congruency': congruency,
            'correct_response': face_key
        })
    else:
        # Building trial
        if i % 4 == 1:
            word = 'BUILDING'
            congruency = 'congruent'
        else:
            word = 'FACE'
            congruency = 'incongruent'
        
        practice_trial_pool.append({
            'image': practice_buildings[i % len(practice_buildings)],
            'image_type': 'building',
            'word': word,
            'congruency': congruency,
            'correct_response': building_key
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
        keys = event.getKeys(keyList=['f', 'j', 'q', 'escape'], timeStamped=practice_stimulus_clock)
        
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
                elif key in ['f', 'j'] and response_key is None:  # Only register first response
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
    
    # Set background color based on reward/penalty type
    if block_trials[0]['type'] == 'reward':
        block_cue_background.fillColor = [0.2, 1, 0.2]  # Green for reward
        block_cue.color = 'white'
    else:
        block_cue_background.fillColor = [1, 0.2, 0.2]  # Red for penalty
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
            keys = event.getKeys(keyList=['f', 'j', 'q', 'escape'], timeStamped=stimulus_clock)
            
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
                    elif key in ['f', 'j'] and response_key is None:  # Only register first response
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
        thisExp.addData('incentive_type', trial['type'])
        thisExp.addData('incentive_name', trial['name'])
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

Press SPACE to begin."""

instruction_stim.draw()
win.flip()
event.waitKeys(keyList=['space'])

# Prepare recognition test trials using STRATEGICALLY SELECTED old items
# Maintain balance across: Reward/Penalty, Congruent/Incongruent, Face/Building

# First, organize all task trials by their properties for strategic selection
reward_cong_face = []
reward_cong_building = []
reward_incong_face = []
reward_incong_building = []
penalty_cong_face = []
penalty_cong_building = []
penalty_incong_face = []
penalty_incong_building = []

for block in mini_blocks:
    for trial in block:
        trial_info = {
            'image': trial['image'],
            'image_type': trial['image_type'],
            'incentive_type': trial['type'],
            'congruency': trial['congruency']
        }
        
        if trial['type'] == 'reward':
            if trial['congruency'] == 'congruent':
                if trial['image_type'] == 'face':
                    reward_cong_face.append(trial_info)
                else:
                    reward_cong_building.append(trial_info)
            else:
                if trial['image_type'] == 'face':
                    reward_incong_face.append(trial_info)
                else:
                    reward_incong_building.append(trial_info)
        else:  # penalty
            if trial['congruency'] == 'congruent':
                if trial['image_type'] == 'face':
                    penalty_cong_face.append(trial_info)
                else:
                    penalty_cong_building.append(trial_info)
            else:
                if trial['image_type'] == 'face':
                    penalty_incong_face.append(trial_info)
                else:
                    penalty_incong_building.append(trial_info)

# Randomly select 5 items from each category to maintain balance
# Target: 5 from each of 8 combinations = 40 total old items
selected_old_items = []
selected_old_items.extend(random.sample(reward_cong_face, min(5, len(reward_cong_face))))
selected_old_items.extend(random.sample(reward_cong_building, min(5, len(reward_cong_building))))
selected_old_items.extend(random.sample(reward_incong_face, min(5, len(reward_incong_face))))
selected_old_items.extend(random.sample(reward_incong_building, min(5, len(reward_incong_building))))
selected_old_items.extend(random.sample(penalty_cong_face, min(5, len(penalty_cong_face))))
selected_old_items.extend(random.sample(penalty_cong_building, min(5, len(penalty_cong_building))))
selected_old_items.extend(random.sample(penalty_incong_face, min(5, len(penalty_incong_face))))
selected_old_items.extend(random.sample(penalty_incong_building, min(5, len(penalty_incong_building))))

print(f"Selected {len(selected_old_items)} old items for recognition")
print(f"  Reward Congruent Face: {len([x for x in selected_old_items if x['incentive_type']=='reward' and x['congruency']=='congruent' and x['image_type']=='face'])}")
print(f"  Reward Congruent Building: {len([x for x in selected_old_items if x['incentive_type']=='reward' and x['congruency']=='congruent' and x['image_type']=='building'])}")
print(f"  Reward Incongruent Face: {len([x for x in selected_old_items if x['incentive_type']=='reward' and x['congruency']=='incongruent' and x['image_type']=='face'])}")
print(f"  Reward Incongruent Building: {len([x for x in selected_old_items if x['incentive_type']=='reward' and x['congruency']=='incongruent' and x['image_type']=='building'])}")
print(f"  Penalty Congruent Face: {len([x for x in selected_old_items if x['incentive_type']=='penalty' and x['congruency']=='congruent' and x['image_type']=='face'])}")
print(f"  Penalty Congruent Building: {len([x for x in selected_old_items if x['incentive_type']=='penalty' and x['congruency']=='congruent' and x['image_type']=='building'])}")
print(f"  Penalty Incongruent Face: {len([x for x in selected_old_items if x['incentive_type']=='penalty' and x['congruency']=='incongruent' and x['image_type']=='face'])}")
print(f"  Penalty Incongruent Building: {len([x for x in selected_old_items if x['incentive_type']=='penalty' and x['congruency']=='incongruent' and x['image_type']=='building'])}")

recognition_trials = []

# Add selected old items
for old_item in selected_old_items:
    recognition_trials.append({
        'image': old_item['image'],
        'image_type': old_item['image_type'],
        'incentive_type': old_item['incentive_type'],
        'congruency': old_item['congruency'],
        'status': 'old'
    })

# Add new items (equal number of new distractors, balanced across image types)
# Use first half of distractors
for img in distractor_faces[:10]:
    recognition_trials.append({
        'image': img,
        'image_type': 'face',
        'incentive_type': 'N/A',  # New items don't have an incentive type
        'congruency': 'N/A',       # New items don't have congruency
        'status': 'new'
    })

for img in distractor_buildings[:10]:
    recognition_trials.append({
        'image': img,
        'image_type': 'building',
        'incentive_type': 'N/A',
        'congruency': 'N/A',
        'status': 'new'
    })

# Randomize order
random.shuffle(recognition_trials)

print(f"Recognition test: {len(recognition_trials)} trials ({len(selected_old_faces) + len(selected_old_buildings)} old + {40} new)")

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
        'incentive_type': recog_trial['incentive_type'],
        'congruency': recog_trial['congruency'],
        'status': recog_trial['status'],
        'response': response,
        'correct': recognition_correct,
        'confidence': confidence
    })
    
    # Save to experiment - including incentive type and congruency
    thisExp.addData('recog_image', recog_trial['image'])
    thisExp.addData('recog_image_type', recog_trial['image_type'])
    thisExp.addData('recog_incentive_type', recog_trial['incentive_type'])
    thisExp.addData('recog_congruency', recog_trial['congruency'])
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

=== FACE-BUILDING TASK PERFORMANCE ===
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