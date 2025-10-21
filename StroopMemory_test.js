/************************** 
 * Stroopmemory_Test *
 **************************/
/**
 * Stroop Task with Reward/Punishment and Cued Recall
 * JavaScript/PsychoJS version for Pavlovia
 */

/**
 * Stroop Task with Reward/Punishment and Cued Recall
 * JavaScript/PsychoJS version for Pavlovia
 */
/**
 * Stroop Task with Reward/Punishment and Cued Recall
 * JavaScript/PsychoJS version for Pavlovia
 */
/**
 * Stroop Task with Reward/Punishment and Cued Recall
 * JavaScript/PsychoJS version for Pavlovia
 */

import { core, data, sound, util, visual } from './lib/psychojs-2021.2.3.js';
const { PsychoJS } = core;
const { TrialHandler, MultiStairHandler } = data;
const { Scheduler } = util;

// Initialize components for Routine "trial"
let trialComponents;
let fixationComponents;
let feedbackComponents;
let blankComponents;
let blockInstructComponents;
let blockFeedbackComponents;
let recallComponents;
let confidenceComponents;

// Store info about the experiment session
let expName = 'Stroop_Task';
let expInfo = {'participant': '', 'session': '001'};

// Data file name
const filename = `data/${expInfo['participant']}_${expInfo['session']}_stroop`;

// Initialize psychoJS
const psychoJS = new PsychoJS({
  debug: true
});

// Open window
psychoJS.window = new visual.Window({
  psychoJS: psychoJS,
  name: 'window',
  fullscr: false,
  color: new util.Color([0, 0, 0]),
  units: 'pix',
  waitBlanking: true,
  size: [1024, 768]
});

// Schedule the experiment
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); }, flowScheduler, dialogCancelScheduler);

// Flowchart of the experiment
flowScheduler.add(updateInfo);
flowScheduler.add(experimentInit);
flowScheduler.add(setupRoutine);
flowScheduler.add(welcomeRoutineBegin());
flowScheduler.add(welcomeRoutineEachFrame());
flowScheduler.add(welcomeRoutineEnd());

// Add block loop
const blocksLoop = new TrialHandler({
  psychoJS: psychoJS,
  nReps: 1,
  method: TrialHandler.Method.RANDOM,
  extraInfo: expInfo,
  trialList: undefined,
  name: 'blocks'
});
psychoJS.experiment.addLoop(blocksLoop);

// Block loop will be populated with our block conditions
flowScheduler.add(blocksLoopBegin(blocksLoop));
flowScheduler.add(blocksLoopScheduler(blocksLoop));
flowScheduler.add(blocksLoopEnd());

// Memory test
flowScheduler.add(memoryInstructionsRoutineBegin());
flowScheduler.add(memoryInstructionsRoutineEachFrame());
flowScheduler.add(memoryInstructionsRoutineEnd());

// Recall loop
const recallLoop = new TrialHandler({
  psychoJS: psychoJS,
  nReps: 1,
  method: TrialHandler.Method.RANDOM,
  extraInfo: expInfo,
  trialList: undefined,
  name: 'recall'
});
psychoJS.experiment.addLoop(recallLoop);

flowScheduler.add(recallLoopBegin(recallLoop));
flowScheduler.add(recallLoopScheduler(recallLoop));
flowScheduler.add(recallLoopEnd());

// Final feedback
flowScheduler.add(finalFeedbackRoutineBegin());
flowScheduler.add(finalFeedbackRoutineEachFrame());
flowScheduler.add(finalFeedbackRoutineEnd());

flowScheduler.add(quitPsychoJS, '', true);

// ============================================================================
// GLOBAL VARIABLES
// ============================================================================

let colors = ['red', 'blue', 'green', 'yellow'];
let colorMap = {
  'red': [1, -1, -1],
  'blue': [-1, -1, 1],
  'green': [-1, 1, -1],
  'yellow': [1, 1, -1]
};

let keyToColor = {
  'r': 'red',
  'b': 'blue',
  'g': 'green',
  'y': 'yellow'
};

// Block definitions
let blocks = [
  {
    type: 'reward',
    magnitude: 'high',
    correct_points: 10,
    incorrect_points: 0,
    name: 'High Reward',
    instruction: 'HIGH REWARD BLOCK\n\nYou can earn 10 points for each CORRECT response.\nIncorrect responses earn 0 points.\n\nPress SPACE to begin.'
  },
  {
    type: 'reward',
    magnitude: 'low',
    correct_points: 2,
    incorrect_points: 0,
    name: 'Low Reward',
    instruction: 'LOW REWARD BLOCK\n\nYou can earn 2 points for each CORRECT response.\nIncorrect responses earn 0 points.\n\nPress SPACE to begin.'
  },
  {
    type: 'punishment',
    magnitude: 'high',
    correct_points: 0,
    incorrect_points: -10,
    name: 'High Punishment',
    instruction: 'HIGH PUNISHMENT BLOCK\n\nYou will lose 10 points for each INCORRECT response.\nCorrect responses lose 0 points.\n\nPress SPACE to begin.'
  },
  {
    type: 'punishment',
    magnitude: 'low',
    correct_points: 0,
    incorrect_points: -2,
    name: 'Low Punishment',
    instruction: 'LOW PUNISHMENT BLOCK\n\nYou will lose 2 points for each INCORRECT response.\nCorrect responses lose 0 points.\n\nPress SPACE to begin.'
  }
];

let total_score = 0;
let total_correct = 0;
let total_trials = 0;
let face_color_pairs = [];
let faceImages = [];
let selectedFaces = [];
let currentBlock;
let currentTrial;
let block_correct;
let block_total;
let block_score_start;

// ============================================================================
// EXPERIMENT INITIALIZATION
// ============================================================================

function experimentInit() {
  // Shuffle blocks
  util.shuffle(blocks);
  
  // Load face images from resources
  // Note: In Pavlovia, you need to upload images to resources folder
  // This assumes images are named face1.jpg, face2.jpg, etc.
  faceImages = [];
  for (let i = 1; i <= 24; i++) {
    faceImages.push(`faces/face${i}.jpg`);
  }
  
  // Shuffle and select faces
  util.shuffle(faceImages);
  selectedFaces = faceImages.slice(0, 24);
  
  // Create trials for each block
  let faceIndex = 0;
  for (let block of blocks) {
    block.trials = [];
    for (let i = 0; i < 6; i++) {
      let word = colors[Math.floor(Math.random() * colors.length)];
      let inkColor = colors[Math.floor(Math.random() * colors.length)];
      
      block.trials.push({
        word: word,
        ink_color: inkColor,
        congruent: word === inkColor,
        correct_response: inkColor,
        face_image: selectedFaces[faceIndex]
      });
      faceIndex++;
    }
    util.shuffle(block.trials);
  }
  
  return Scheduler.Event.NEXT;
}

function setupRoutine() {
  return async function() {
    // Initialize components
    return Scheduler.Event.NEXT;
  };
}

function updateInfo() {
  expInfo['date'] = util.MonotonicClock.getDateStr();
  expInfo['expName'] = expName;
  
  // Setup data file
  psychoJS.experiment.dataFileName = filename;
  
  return Scheduler.Event.NEXT;
}

// ============================================================================
// WELCOME ROUTINE
// ============================================================================

let welcomeText;
let welcomeKey;

function welcomeRoutineBegin() {
  return async function() {
    // Initialize welcome components
    welcomeText = new visual.TextStim({
      win: psychoJS.window,
      name: 'welcomeText',
      text: 'STROOP TASK\n\nYou will see color words presented in colored ink, along with a face image.\n\nYour task: Press the key corresponding to the INK COLOR, not the word.\n\nKeys:\nR = Red\nB = Blue\nG = Green\nY = Yellow\n\nYou have 3 seconds to respond.\n\nThe experiment has 4 blocks with different point systems.\nYou will earn or lose points based on your performance.\n\nIMPORTANT: Try to remember which face goes with which INK COLOR.\nYou will be tested on this later.\n\nPress SPACE to begin.',
      font: 'Arial',
      units: 'pix',
      pos: [0, 0],
      height: 30,
      wrapWidth: 900,
      color: new util.Color('white')
    });
    
    welcomeKey = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
    
    welcomeText.setAutoDraw(true);
    welcomeKey.start();
    
    return Scheduler.Event.NEXT;
  };
}

function welcomeRoutineEachFrame() {
  return async function() {
    let theseKeys = welcomeKey.getKeys({keyList: ['space'], waitRelease: false});
    if (theseKeys.length > 0) {
      return Scheduler.Event.NEXT;
    }
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function welcomeRoutineEnd() {
  return async function() {
    welcomeText.setAutoDraw(false);
    welcomeKey.stop();
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// BLOCK LOOP
// ============================================================================

function blocksLoopBegin(blocksLoop) {
  return async function() {
    // Setup the loop
    blocksLoop.trialList = blocks;
    blocksLoop.nReps = 1;
    
    return Scheduler.Event.NEXT;
  };
}

function blocksLoopScheduler(blocksLoop) {
  return async function() {
    for (const thisBlock of blocksLoop) {
      currentBlock = thisBlock;
      
      // Block instruction
      await blockInstructRoutineBegin()();
      await blockInstructRoutineEachFrame()();
      await blockInstructRoutineEnd()();
      
      // Reset block variables
      block_correct = 0;
      block_total = 0;
      block_score_start = total_score;
      
      // Trial loop
      for (let trialNum = 0; trialNum < currentBlock.trials.length; trialNum++) {
        currentTrial = currentBlock.trials[trialNum];
        
        // Fixation
        await fixationRoutineBegin()();
        await fixationRoutineEachFrame()();
        await fixationRoutineEnd()();
        
        // Stroop trial
        await stroopRoutineBegin()();
        await stroopRoutineEachFrame()();
        await stroopRoutineEnd()();
        
        // Feedback
        await feedbackRoutineBegin()();
        await feedbackRoutineEachFrame()();
        await feedbackRoutineEnd()();
        
        // Blank
        await blankRoutineBegin()();
        await blankRoutineEachFrame()();
        await blankRoutineEnd()();
      }
      
      // Block feedback
      await blockFeedbackRoutineBegin()();
      await blockFeedbackRoutineEachFrame()();
      await blockFeedbackRoutineEnd()();
    }
    
    return Scheduler.Event.NEXT;
  };
}

function blocksLoopEnd() {
  return async function() {
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// BLOCK INSTRUCTION ROUTINE
// ============================================================================

let blockInstructText;
let blockInstructKey;

function blockInstructRoutineBegin() {
  return async function() {
    blockInstructText = new visual.TextStim({
      win: psychoJS.window,
      name: 'blockInstructText',
      text: currentBlock.instruction,
      font: 'Arial',
      units: 'pix',
      pos: [0, 0],
      height: 30,
      wrapWidth: 900,
      color: new util.Color('white')
    });
    
    blockInstructKey = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
    
    blockInstructText.setAutoDraw(true);
    blockInstructKey.start();
    
    return Scheduler.Event.NEXT;
  };
}

function blockInstructRoutineEachFrame() {
  return async function() {
    let theseKeys = blockInstructKey.getKeys({keyList: ['space'], waitRelease: false});
    if (theseKeys.length > 0) {
      return Scheduler.Event.NEXT;
    }
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function blockInstructRoutineEnd() {
  return async function() {
    blockInstructText.setAutoDraw(false);
    blockInstructKey.stop();
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// FIXATION ROUTINE
// ============================================================================

let fixationText;
let fixationClock;

function fixationRoutineBegin() {
  return async function() {
    fixationText = new visual.TextStim({
      win: psychoJS.window,
      name: 'fixationText',
      text: '+',
      font: 'Arial',
      units: 'pix',
      pos: [0, 0],
      height: 50,
      color: new util.Color('white')
    });
    
    fixationClock = new util.Clock();
    fixationText.setAutoDraw(true);
    
    return Scheduler.Event.NEXT;
  };
}

function fixationRoutineEachFrame() {
  return async function() {
    if (fixationClock.getTime() >= 0.5) {
      return Scheduler.Event.NEXT;
    }
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function fixationRoutineEnd() {
  return async function() {
    fixationText.setAutoDraw(false);
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// STROOP TRIAL ROUTINE
// ============================================================================

let stroopText;
let faceImage;
let stroopKey;
let stroopClock;
let stroopResponse;
let stroopRT;

function stroopRoutineBegin() {
  return async function() {
    // Face image
    faceImage = new visual.ImageStim({
      win: psychoJS.window,
      name: 'faceImage',
      image: currentTrial.face_image,
      units: 'pix',
      pos: [0, 100],
      size: [250, 333]
    });
    
    // Stroop word
    stroopText = new visual.TextStim({
      win: psychoJS.window,
      name: 'stroopText',
      text: currentTrial.word.toUpperCase(),
      font: 'Arial',
      units: 'pix',
      pos: [0, -150],
      height: 60,
      color: new util.Color(colorMap[currentTrial.ink_color]),
      bold: true
    });
    
    stroopKey = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
    stroopClock = new util.Clock();
    
    faceImage.setAutoDraw(true);
    stroopText.setAutoDraw(true);
    stroopKey.start();
    stroopKey.clock.reset();
    
    stroopResponse = null;
    stroopRT = null;
    
    return Scheduler.Event.NEXT;
  };
}

function stroopRoutineEachFrame() {
  return async function() {
    let theseKeys = stroopKey.getKeys({keyList: ['r', 'b', 'g', 'y'], waitRelease: false});
    
    if (theseKeys.length > 0) {
      stroopResponse = theseKeys[0].name;
      stroopRT = theseKeys[0].rt;
      return Scheduler.Event.NEXT;
    }
    
    if (stroopClock.getTime() >= 3.0) {
      return Scheduler.Event.NEXT;
    }
    
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function stroopRoutineEnd() {
  return async function() {
    faceImage.setAutoDraw(false);
    stroopText.setAutoDraw(false);
    stroopKey.stop();
    
    // Determine accuracy
    let correct = false;
    if (stroopResponse && stroopResponse in keyToColor) {
      let responseColor = keyToColor[stroopResponse];
      correct = (responseColor === currentTrial.correct_response);
    }
    
    // Update statistics
    block_total++;
    total_trials++;
    if (correct) {
      block_correct++;
      total_correct++;
    }
    
    // Calculate points
    let pointsChange;
    if (correct) {
      pointsChange = currentBlock.correct_points;
    } else {
      pointsChange = currentBlock.incorrect_points;
    }
    total_score += pointsChange;
    
    // Store trial data
    psychoJS.experiment.addData('block_name', currentBlock.name);
    psychoJS.experiment.addData('condition_type', currentBlock.type);
    psychoJS.experiment.addData('magnitude', currentBlock.magnitude);
    psychoJS.experiment.addData('word', currentTrial.word);
    psychoJS.experiment.addData('ink_color', currentTrial.ink_color);
    psychoJS.experiment.addData('congruent', currentTrial.congruent);
    psychoJS.experiment.addData('face_image', currentTrial.face_image);
    psychoJS.experiment.addData('response_key', stroopResponse);
    psychoJS.experiment.addData('response_color', keyToColor[stroopResponse] || 'none');
    psychoJS.experiment.addData('rt', stroopRT);
    psychoJS.experiment.addData('correct', correct);
    psychoJS.experiment.addData('points_change', pointsChange);
    psychoJS.experiment.addData('total_score', total_score);
    
    // Store for recall
    face_color_pairs.push({
      face_image: currentTrial.face_image,
      ink_color: currentTrial.ink_color,
      word: currentTrial.word
    });
    
    // Save for feedback routine
    window.lastCorrect = correct;
    window.lastPointsChange = pointsChange;
    
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// FEEDBACK ROUTINE
// ============================================================================

let feedbackText;
let feedbackClock;

function feedbackRoutineBegin() {
  return async function() {
    let feedbackMsg;
    let feedbackColor;
    
    if (window.lastCorrect) {
      feedbackMsg = `Correct! ${window.lastPointsChange >= 0 ? '+' : ''}${window.lastPointsChange} points\nTotal Score: ${total_score}`;
      feedbackColor = 'green';
    } else {
      feedbackMsg = `Incorrect! ${window.lastPointsChange >= 0 ? '+' : ''}${window.lastPointsChange} points\nTotal Score: ${total_score}`;
      feedbackColor = 'red';
    }
    
    feedbackText = new visual.TextStim({
      win: psychoJS.window,
      name: 'feedbackText',
      text: feedbackMsg,
      font: 'Arial',
      units: 'pix',
      pos: [0, 0],
      height: 40,
      color: new util.Color(feedbackColor)
    });
    
    feedbackClock = new util.Clock();
    feedbackText.setAutoDraw(true);
    
    return Scheduler.Event.NEXT;
  };
}

function feedbackRoutineEachFrame() {
  return async function() {
    if (feedbackClock.getTime() >= 1.0) {
      return Scheduler.Event.NEXT;
    }
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function feedbackRoutineEnd() {
  return async function() {
    feedbackText.setAutoDraw(false);
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// BLANK ROUTINE
// ============================================================================

let blankClock;

function blankRoutineBegin() {
  return async function() {
    blankClock = new util.Clock();
    return Scheduler.Event.NEXT;
  };
}

function blankRoutineEachFrame() {
  return async function() {
    if (blankClock.getTime() >= 1.0) {
      return Scheduler.Event.NEXT;
    }
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function blankRoutineEnd() {
  return async function() {
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// BLOCK FEEDBACK ROUTINE
// ============================================================================

let blockFeedbackText;
let blockFeedbackKey;

function blockFeedbackRoutineBegin() {
  return async function() {
    let blockAccuracy = (block_correct / block_total * 100).toFixed(1);
    let blockScoreChange = total_score - block_score_start;
    
    let blockFeedbackMsg = `BLOCK COMPLETE\n\nBlock: ${currentBlock.name}\nAccuracy: ${block_correct}/${block_total} (${blockAccuracy}%)\nPoints this block: ${blockScoreChange >= 0 ? '+' : ''}${blockScoreChange}\nTotal Score: ${total_score}\n\nPress SPACE to continue.`;
    
    blockFeedbackText = new visual.TextStim({
      win: psychoJS.window,
      name: 'blockFeedbackText',
      text: blockFeedbackMsg,
      font: 'Arial',
      units: 'pix',
      pos: [0, 0],
      height: 30,
      wrapWidth: 900,
      color: new util.Color('white')
    });
    
    blockFeedbackKey = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
    
    blockFeedbackText.setAutoDraw(true);
    blockFeedbackKey.start();
    
    return Scheduler.Event.NEXT;
  };
}

function blockFeedbackRoutineEachFrame() {
  return async function() {
    let theseKeys = blockFeedbackKey.getKeys({keyList: ['space'], waitRelease: false});
    if (theseKeys.length > 0) {
      return Scheduler.Event.NEXT;
    }
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function blockFeedbackRoutineEnd() {
  return async function() {
    blockFeedbackText.setAutoDraw(false);
    blockFeedbackKey.stop();
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// MEMORY TEST INSTRUCTIONS
// ============================================================================

let memoryInstructText;
let memoryInstructKey;

function memoryInstructionsRoutineBegin() {
  return async function() {
    // Shuffle recall trials
    util.shuffle(face_color_pairs);
    
    memoryInstructText = new visual.TextStim({
      win: psychoJS.window,
      name: 'memoryInstructText',
      text: 'MEMORY TEST\n\nYou will now see the faces again.\n\nFor each face, press the key for the INK COLOR that appeared with it.\n(Same keys as before: R, B, G, Y)\n\nThen rate your confidence from 1 to 7.\n\nPress SPACE to begin.',
      font: 'Arial',
      units: 'pix',
      pos: [0, 0],
      height: 30,
      wrapWidth: 900,
      color: new util.Color('white')
    });
    
    memoryInstructKey = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
    
    memoryInstructText.setAutoDraw(true);
    memoryInstructKey.start();
    
    return Scheduler.Event.NEXT;
  };
}

function memoryInstructionsRoutineEachFrame() {
  return async function() {
    let theseKeys = memoryInstructKey.getKeys({keyList: ['space'], waitRelease: false});
    if (theseKeys.length > 0) {
      return Scheduler.Event.NEXT;
    }
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function memoryInstructionsRoutineEnd() {
  return async function() {
    memoryInstructText.setAutoDraw(false);
    memoryInstructKey.stop();
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// RECALL LOOP
// ============================================================================

let recallData = [];
let currentRecallPair;

function recallLoopBegin(recallLoop) {
  return async function() {
    recallLoop.trialList = face_color_pairs;
    recallLoop.nReps = 1;
    return Scheduler.Event.NEXT;
  };
}

function recallLoopScheduler(recallLoop) {
  return async function() {
    for (const thisPair of face_color_pairs) {
      currentRecallPair = thisPair;
      
      // Color recall
      await recallColorRoutineBegin()();
      await recallColorRoutineEachFrame()();
      await recallColorRoutineEnd()();
      
      // Confidence rating
      await confidenceRoutineBegin()();
      await confidenceRoutineEachFrame()();
      await confidenceRoutineEnd()();
    }
    
    return Scheduler.Event.NEXT;
  };
}

function recallLoopEnd() {
  return async function() {
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// RECALL COLOR ROUTINE
// ============================================================================

let recallFaceImage;
let recallPromptText;
let recallColorKey;
let recallResponse;

function recallColorRoutineBegin() {
  return async function() {
    recallFaceImage = new visual.ImageStim({
      win: psychoJS.window,
      name: 'recallFaceImage',
      image: currentRecallPair.face_image,
      units: 'pix',
      pos: [0, 100],
      size: [250, 333]
    });
    
    recallPromptText = new visual.TextStim({
      win: psychoJS.window,
      name: 'recallPromptText',
      text: 'What INK COLOR appeared with this face?',
      font: 'Arial',
      units: 'pix',
      pos: [0, -200],
      height: 25,
      color: new util.Color('white')
    });
    
    recallColorKey = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
    
    recallFaceImage.setAutoDraw(true);
    recallPromptText.setAutoDraw(true);
    recallColorKey.start();
    
    return Scheduler.Event.NEXT;
  };
}

function recallColorRoutineEachFrame() {
  return async function() {
    let theseKeys = recallColorKey.getKeys({keyList: ['r', 'b', 'g', 'y'], waitRelease: false});
    if (theseKeys.length > 0) {
      recallResponse = theseKeys[0].name;
      return Scheduler.Event.NEXT;
    }
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function recallColorRoutineEnd() {
  return async function() {
    recallFaceImage.setAutoDraw(false);
    recallPromptText.setAutoDraw(false);
    recallColorKey.stop();
    
    // Determine accuracy
    let responseColor = keyToColor[recallResponse] || 'none';
    let recallCorrect = (responseColor === currentRecallPair.ink_color);
    
    // Store temporarily
    window.lastRecallCorrect = recallCorrect;
    window.lastRecallResponseColor = responseColor;
    
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// CONFIDENCE RATING ROUTINE
// ============================================================================

let confidenceFaceImage;
let confidencePromptText;
let confidenceScaleText;
let confidenceKey;
let confidenceRating;

function confidenceRoutineBegin() {
  return async function() {
    confidenceFaceImage = new visual.ImageStim({
      win: psychoJS.window,
      name: 'confidenceFaceImage',
      image: currentRecallPair.face_image,
      units: 'pix',
      pos: [0, 100],
      size: [250, 333]
    });
    
    confidencePromptText = new visual.TextStim({
      win: psychoJS.window,
      name: 'confidencePromptText',
      text: 'How confident are you? (1=not at all, 7=very confident)',
      font: 'Arial',
      units: 'pix',
      pos: [0, -250],
      height: 25,
      color: new util.Color('white')
    });
    
    confidenceScaleText = new visual.TextStim({
      win: psychoJS.window,
      name: 'confidenceScaleText',
      text: '1    2    3    4    5    6    7',
      font: 'Arial',
      units: 'pix',
      pos: [0, -200],
      height: 30,
      color: new util.Color('white')
    });
    
    confidenceKey = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
    
    confidenceFaceImage.setAutoDraw(true);
    confidencePromptText.setAutoDraw(true);
    confidenceScaleText.setAutoDraw(true);
    confidenceKey.start();
    
    return Scheduler.Event.NEXT;
  };
}

function confidenceRoutineEachFrame() {
  return async function() {
    let theseKeys = confidenceKey.getKeys({keyList: ['1', '2', '3', '4', '5', '6', '7'], waitRelease: false});
    if (theseKeys.length > 0) {
      confidenceRating = parseInt(theseKeys[0].name);
      return Scheduler.Event.NEXT;
    }
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function confidenceRoutineEnd() {
  return async function() {
    confidenceFaceImage.setAutoDraw(false);
    confidencePromptText.setAutoDraw(false);
    confidenceScaleText.setAutoDraw(false);
    confidenceKey.stop();
    
    // Store recall data
    recallData.push({
      correct: window.lastRecallCorrect,
      confidence: confidenceRating
    });
    
    // Save to experiment data
    psychoJS.experiment.addData('recall_face', currentRecallPair.face_image);
    psychoJS.experiment.addData('recall_correct_color', currentRecallPair.ink_color);
    psychoJS.experiment.addData('recall_word', currentRecallPair.word);
    psychoJS.experiment.addData('recall_response_color', window.lastRecallResponseColor);
    psychoJS.experiment.addData('recall_correct', window.lastRecallCorrect);
    psychoJS.experiment.addData('recall_confidence', confidenceRating);
    
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// FINAL FEEDBACK ROUTINE
// ============================================================================

let finalFeedbackText;
let finalFeedbackKey;

function finalFeedbackRoutineBegin() {
  return async function() {
    // Calculate overall performance metrics
    let overallAccuracy = (total_correct / total_trials * 100).toFixed(1);
    let totalRecall = recallData.length;
    let correctRecall = recallData.filter(item => item.correct).length;
    let recallAccuracy = (correctRecall / totalRecall * 100).toFixed(1);
    let averageConfidence = (recallData.reduce((sum, item) => sum + item.confidence, 0) / totalRecall).toFixed(2);
    
    // Calculate mean RT for correct responses
    let correctRTs = [];
    for (let i = 0; i < psychoJS.experiment.entries.length; i++) {
      let entry = psychoJS.experiment.entries[i];
      if (entry.correct === true && entry.rt !== null && entry.rt !== undefined) {
        correctRTs.push(entry.rt);
      }
    }
    let meanRT = correctRTs.length > 0 ? (correctRTs.reduce((a, b) => a + b, 0) / correctRTs.length).toFixed(2) : 0;
    
    let finalMsg = `EXPERIMENT COMPLETE!\n\n=== STROOP TASK PERFORMANCE ===\nOverall Accuracy: ${total_correct}/${total_trials} (${overallAccuracy}%)\nMean Response Time: ${meanRT} seconds\nFinal Score: ${total_score} points\n\n=== MEMORY TEST PERFORMANCE ===\nRecall Accuracy: ${correctRecall}/${totalRecall} (${recallAccuracy}%)\nAverage Confidence: ${averageConfidence} / 7\n\nThank you for participating!\n\nPress SPACE to exit.`;
    
    finalFeedbackText = new visual.TextStim({
      win: psychoJS.window,
      name: 'finalFeedbackText',
      text: finalMsg,
      font: 'Arial',
      units: 'pix',
      pos: [0, 0],
      height: 30,
      wrapWidth: 900,
      color: new util.Color('white')
    });
    
    finalFeedbackKey = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
    
    finalFeedbackText.setAutoDraw(true);
    finalFeedbackKey.start();
    
    return Scheduler.Event.NEXT;
  };
}

function finalFeedbackRoutineEachFrame() {
  return async function() {
    let theseKeys = finalFeedbackKey.getKeys({keyList: ['space'], waitRelease: false});
    if (theseKeys.length > 0) {
      return Scheduler.Event.NEXT;
    }
    return Scheduler.Event.FLIP_REPEAT;
  };
}

function finalFeedbackRoutineEnd() {
  return async function() {
    finalFeedbackText.setAutoDraw(false);
    finalFeedbackKey.stop();
    return Scheduler.Event.NEXT;
  };
}

// ============================================================================
// QUIT PSYCHOJS
// ============================================================================

function quitPsychoJS(message, isCompleted) {
  psychoJS.experiment.nextEntry();
  psychoJS.window.close();
  psychoJS.quit({message: message, isCompleted: isCompleted});
  
  return Scheduler.Event.QUIT;
}

// Start the experiment
psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  resources: [
    // Add all your face images here
    {name: 'faces/face1.jpg', path: 'resources/faces/face1.jpg'},
    {name: 'faces/face2.jpg', path: 'resources/faces/face2.jpg'},
    {name: 'faces/face3.jpg', path: 'resources/faces/face3.jpg'},
    {name: 'faces/face4.jpg', path: 'resources/faces/face4.jpg'},
    {name: 'faces/face5.jpg', path: 'resources/faces/face5.jpg'},
    {name: 'faces/face6.jpg', path: 'resources/faces/face6.jpg'},
    {name: 'faces/face7.jpg', path: 'resources/faces/face7.jpg'},
    {name: 'faces/face8.jpg', path: 'resources/faces/face8.jpg'},
    {name: 'faces/face9.jpg', path: 'resources/faces/face9.jpg'},
    {name: 'faces/face10.jpg', path: 'resources/faces/face10.jpg'},
    {name: 'faces/face11.jpg', path: 'resources/faces/face11.jpg'},
    {name: 'faces/face12.jpg', path: 'resources/faces/face12.jpg'},
    {name: 'faces/face13.jpg', path: 'resources/faces/face13.jpg'},
    {name: 'faces/face14.jpg', path: 'resources/faces/face14.jpg'},
    {name: 'faces/face15.jpg', path: 'resources/faces/face15.jpg'},
    {name: 'faces/face16.jpg', path: 'resources/faces/face16.jpg'},
    {name: 'faces/face17.jpg', path: 'resources/faces/face17.jpg'},
    {name: 'faces/face18.jpg', path: 'resources/faces/face18.jpg'},
    {name: 'faces/face19.jpg', path: 'resources/faces/face19.jpg'},
    {name: 'faces/face20.jpg', path: 'resources/faces/face20.jpg'},
    {name: 'faces/face21.jpg', path: 'resources/faces/face21.jpg'},
    {name: 'faces/face22.jpg', path: 'resources/faces/face22.jpg'},
    {name: 'faces/face23.jpg', path: 'resources/faces/face23.jpg'},
    {name: 'faces/face24.jpg', path: 'resources/faces/face24.jpg'}
  ]
});

psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); }, flowScheduler, dialogCancelScheduler);

dialogCancelScheduler.add(quitPsychoJS, '', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo
});
