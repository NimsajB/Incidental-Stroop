/************************** 
 * Stroopmemory_Test *
 **************************/

import { core, data, sound, util, visual, hardware } from './lib/psychojs-2025.2.0.js';
const { PsychoJS } = core;
const { TrialHandler, MultiStairHandler } = data;
const { Scheduler } = util;
//some handy aliases as in the psychopy scripts;
const { abs, sin, cos, PI: pi, sqrt } = Math;
const { round } = util;


// store info about the experiment session:
let expName = 'StroopMemory_test';  // from the Builder filename that created this script
let expInfo = {
    'participant': `${util.pad(Number.parseFloat(util.randint(0, 999999)).toFixed(0), 6)}`,
    'session': '"001"',
};
let PILOTING = util.getUrlParameters().has('__pilotToken');

// Start code blocks for 'Before Experiment'
// init psychoJS:
const psychoJS = new PsychoJS({
  debug: true
});

// open window:
psychoJS.openWindow({
  fullscr: true,
  color: new util.Color([0,0,0]),
  units: 'height',
  waitBlanking: true,
  backgroundImage: '',
  backgroundFit: 'none',
});
// schedule the experiment:
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); },flowScheduler, dialogCancelScheduler);

// flowScheduler gets run if the participants presses OK
flowScheduler.add(updateInfo); // add timeStamp
flowScheduler.add(experimentInit);
flowScheduler.add(Setup_CodeRoutineBegin());
flowScheduler.add(Setup_CodeRoutineEachFrame());
flowScheduler.add(Setup_CodeRoutineEnd());
flowScheduler.add(WelcomeRoutineBegin());
flowScheduler.add(WelcomeRoutineEachFrame());
flowScheduler.add(WelcomeRoutineEnd());
const Block_LoopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(Block_LoopLoopBegin(Block_LoopLoopScheduler));
flowScheduler.add(Block_LoopLoopScheduler);
flowScheduler.add(Block_LoopLoopEnd);









flowScheduler.add(Block_FeedbackRoutineBegin());
flowScheduler.add(Block_FeedbackRoutineEachFrame());
flowScheduler.add(Block_FeedbackRoutineEnd());
flowScheduler.add(Memory_InstrurctionsRoutineBegin());
flowScheduler.add(Memory_InstrurctionsRoutineEachFrame());
flowScheduler.add(Memory_InstrurctionsRoutineEnd());
const Recall_LoopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(Recall_LoopLoopBegin(Recall_LoopLoopScheduler));
flowScheduler.add(Recall_LoopLoopScheduler);
flowScheduler.add(Recall_LoopLoopEnd);




flowScheduler.add(Final_FeedbackRoutineBegin());
flowScheduler.add(Final_FeedbackRoutineEachFrame());
flowScheduler.add(Final_FeedbackRoutineEnd());
flowScheduler.add(quitPsychoJS, 'Thank you for your patience.', true);

// quit if user presses Cancel in dialog box:
dialogCancelScheduler.add(quitPsychoJS, 'Thank you for your patience.', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  resources: [
    // resources:
    {'name': 'default.png', 'path': 'https://pavlovia.org/assets/default/default.png'},
  ]
});

psychoJS.experimentLogger.setLevel(core.Logger.ServerLevel.INFO);

async function updateInfo() {
  currentLoop = psychoJS.experiment;  // right now there are no loops
  expInfo['date'] = util.MonotonicClock.getDateStr();  // add a simple timestamp
  expInfo['expName'] = expName;
  expInfo['psychopyVersion'] = '2025.2.0';
  expInfo['OS'] = window.navigator.platform;


  // store frame rate of monitor if we can measure it successfully
  expInfo['frameRate'] = psychoJS.window.getActualFrameRate();
  if (typeof expInfo['frameRate'] !== 'undefined')
    frameDur = 1.0 / Math.round(expInfo['frameRate']);
  else
    frameDur = 1.0 / 60.0; // couldn't get a reliable measure so guess

  // add info from the URL:
  util.addInfoFromUrl(expInfo);
  

  
  psychoJS.experiment.dataFileName = (("." + "/") + `data/${expInfo["participant"]}_${expName}_${expInfo["date"]}`);
  psychoJS.experiment.field_separator = '\t';


  return Scheduler.Event.NEXT;
}

async function experimentInit() {
  // Initialize components for Routine "Setup_Code"
  Setup_CodeClock = new util.Clock();
  text = new visual.TextStim({
    win: psychoJS.window,
    name: 'text',
    text: 'Loading…',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Run 'Begin Experiment' code from Setup_Code_2
  import * as random from 'random';
  import * as os from 'os';
  colors = ["red", "blue", "green", "yellow"];
  key_to_color = {"r": "red", "b": "blue", "g": "green", "y": "yellow"};
  blocks = [{"type": "reward", "magnitude": "high", "correct_points": 10, "incorrect_points": 0, "name": "High Reward", "instruction": "HIGH REWARD BLOCK\n\nYou can earn 10 points for each CORRECT response.\nIncorrect responses earn 0 points.\n\nPress SPACE to begin."}, {"type": "reward", "magnitude": "low", "correct_points": 2, "incorrect_points": 0, "name": "Low Reward", "instruction": "LOW REWARD BLOCK\n\nYou can earn 2 points for each CORRECT response.\nIncorrect responses earn 0 points.\n\nPress SPACE to begin."}, {"type": "punishment", "magnitude": "high", "correct_points": 0, "incorrect_points": (- 10), "name": "High Punishment", "instruction": "HIGH PUNISHMENT BLOCK\n\nYou will lose 10 points for each INCORRECT response.\nCorrect responses lose 0 points.\n\nPress SPACE to begin."}, {"type": "punishment", "magnitude": "low", "correct_points": 0, "incorrect_points": (- 2), "name": "Low Punishment", "instruction": "LOW PUNISHMENT BLOCK\n\nYou will lose 2 points for each INCORRECT response.\nCorrect responses lose 0 points.\n\nPress SPACE to begin."}];
  Math.random.shuffle(blocks);
  face_folder = "resources/faces";
  face_images = [];
  for (var i, _pj_c = 0, _pj_a = util.range(1, 25), _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
      i = _pj_a[_pj_c];
      face_images.push(`${face_folder}/face${i}.jpg`);
  }
  Math.random.shuffle(face_images);
  face_index = 0;
  for (var block, _pj_c = 0, _pj_a = blocks, _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
      block = _pj_a[_pj_c];
      block["trials"] = [];
      for (var i, _pj_f = 0, _pj_d = util.range(6), _pj_e = _pj_d.length; (_pj_f < _pj_e); _pj_f += 1) {
          i = _pj_d[_pj_f];
          word = Math.random.choice(colors);
          ink_color = Math.random.choice(colors);
          block["trials"].push({"word": word, "ink_color": ink_color, "congruent": (word === ink_color), "correct_response": ink_color, "face_image": face_images[face_index]});
          face_index += 1;
      }
      Math.random.shuffle(block["trials"]);
  }
  total_score = 0;
  total_correct = 0;
  total_trials = 0;
  face_color_pairs = [];
  recall_data = [];
  
  // Initialize components for Routine "Welcome"
  WelcomeClock = new util.Clock();
  Welcome_Text = new visual.TextStim({
    win: psychoJS.window,
    name: 'Welcome_Text',
    text: '\n\nYou will see color words presented in colored ink, along with a face image.\n\nYour task: Press the key corresponding to the INK COLOR, not the word.\n\nKeys:\nR = Red, B = Blue, G = Green, Y = Yellow\n\nYou have 3 seconds to respond.\n\nThe experiment has 4 blocks with different point systems.\nYou will earn or lose points based on your performance.\n\nIMPORTANT: Try to remember which face goes with which INK COLOR.\nYou will be tested on this later.\n\nPress SPACE to begin.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  welcome_key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "Block_Instruction"
  Block_InstructionClock = new util.Clock();
  // Initialize components for Routine "trial_loop"
  trial_loopClock = new util.Clock();
  // Initialize components for Routine "Fixation"
  FixationClock = new util.Clock();
  fixation_cross = new visual.TextStim({
    win: psychoJS.window,
    name: 'fixation_cross',
    text: '+',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "Stroop_Trial"
  Stroop_TrialClock = new util.Clock();
  face_stim = new visual.ImageStim({
    win : psychoJS.window,
    name : 'face_stim', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [0.5, 0.5],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : 0.0 
  });
  stroop_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'stroop_text',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  stroop_key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "Feedback"
  FeedbackClock = new util.Clock();
  feedback_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'feedback_text',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "Blank"
  BlankClock = new util.Clock();
  blank_text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'blank_text_2',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "Block_Feedback"
  Block_FeedbackClock = new util.Clock();
  block_feedback_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'block_feedback_text',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  block_feedback_key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "Memory_Instrurctions"
  Memory_InstrurctionsClock = new util.Clock();
  memory_instr_text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'memory_instr_text_2',
    text: 'MEMORY TEST\n\nYou will now see the faces again.\n\nFor each face, press the key for the INK COLOR that appeared with it.\n(Same keys as before: R, B, G, Y)\n\nThen rate your confidence from 1 to 7.\n\nPress SPACE to begin.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  key_resp = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "recall_loop"
  recall_loopClock = new util.Clock();
  // Initialize components for Routine "Recall_Trial"
  Recall_TrialClock = new util.Clock();
  recall_face = new visual.ImageStim({
    win : psychoJS.window,
    name : 'recall_face', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [0.5, 0.5],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : 0.0 
  });
  Recall_prompt = new visual.TextStim({
    win: psychoJS.window,
    name: 'Recall_prompt',
    text: 'What INK COLOR appeared with this face?',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.5)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  recall_key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "Confidence_Rating"
  Confidence_RatingClock = new util.Clock();
  conf_scale = new visual.TextStim({
    win: psychoJS.window,
    name: 'conf_scale',
    text: '1    2    3    4    5    6    7',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  conf_key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_2',
    text: 'How confident are you? (1=not at all, 7=very confident)',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.5], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  // Initialize components for Routine "Final_Feedback"
  Final_FeedbackClock = new util.Clock();
  final_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'final_text',
    text: 'Any text\n\nincluding line breaks',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  final_key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Create some handy timers
  globalClock = new util.Clock();  // to track the time since experiment started
  routineTimer = new util.CountdownTimer();  // to track time remaining of each (non-slip) routine
  
  return Scheduler.Event.NEXT;
}

function Setup_CodeRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Setup_Code' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Setup_CodeClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    Setup_CodeMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('Setup_Code.started', globalClock.getTime());
    Setup_CodeMaxDuration = null
    // keep track of which components have finished
    Setup_CodeComponents = [];
    Setup_CodeComponents.push(text);
    
    for (const thisComponent of Setup_CodeComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}

function Setup_CodeRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Setup_Code' ---
    // get current time
    t = Setup_CodeClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text* updates
    if (t >= 0.0 && text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text.tStart = t;  // (not accounting for frame time here)
      text.frameNStart = frameN;  // exact frame index
      
      text.setAutoDraw(true);
    }
    
    
    // if text is active this frame...
    if (text.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (text.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      text.tStop = t;  // not accounting for scr refresh
      text.frameNStop = frameN;  // exact frame index
      // update status
      text.status = PsychoJS.Status.FINISHED;
      text.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of Setup_CodeComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}

function Setup_CodeRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Setup_Code' ---
    for (const thisComponent of Setup_CodeComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('Setup_Code.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (Setup_CodeMaxDurationReached) {
        Setup_CodeClock.add(Setup_CodeMaxDuration);
    } else {
        Setup_CodeClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}

function WelcomeRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Welcome' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    WelcomeClock.reset();
    routineTimer.reset();
    WelcomeMaxDurationReached = false;
    // update component parameters for each repeat
    welcome_key.keys = undefined;
    welcome_key.rt = undefined;
    _welcome_key_allKeys = [];
    psychoJS.experiment.addData('Welcome.started', globalClock.getTime());
    WelcomeMaxDuration = null
    // keep track of which components have finished
    WelcomeComponents = [];
    WelcomeComponents.push(Welcome_Text);
    WelcomeComponents.push(welcome_key);
    
    for (const thisComponent of WelcomeComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}

function WelcomeRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Welcome' ---
    // get current time
    t = WelcomeClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *Welcome_Text* updates
    if (t >= 0.0 && Welcome_Text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Welcome_Text.tStart = t;  // (not accounting for frame time here)
      Welcome_Text.frameNStart = frameN;  // exact frame index
      
      Welcome_Text.setAutoDraw(true);
    }
    
    
    // if Welcome_Text is active this frame...
    if (Welcome_Text.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *welcome_key* updates
    if (t >= 0.0 && welcome_key.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      welcome_key.tStart = t;  // (not accounting for frame time here)
      welcome_key.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { welcome_key.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { welcome_key.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { welcome_key.clearEvents(); });
    }
    
    // if welcome_key is active this frame...
    if (welcome_key.status === PsychoJS.Status.STARTED) {
      let theseKeys = welcome_key.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _welcome_key_allKeys = _welcome_key_allKeys.concat(theseKeys);
      if (_welcome_key_allKeys.length > 0) {
        welcome_key.keys = _welcome_key_allKeys[_welcome_key_allKeys.length - 1].name;  // just the last key pressed
        welcome_key.rt = _welcome_key_allKeys[_welcome_key_allKeys.length - 1].rt;
        welcome_key.duration = _welcome_key_allKeys[_welcome_key_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of WelcomeComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}

function WelcomeRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Welcome' ---
    for (const thisComponent of WelcomeComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('Welcome.stopped', globalClock.getTime());
    // update the trial handler
    if (currentLoop instanceof MultiStairHandler) {
      currentLoop.addResponse(welcome_key.corr, level);
    }
    psychoJS.experiment.addData('welcome_key.keys', welcome_key.keys);
    if (typeof welcome_key.keys !== 'undefined') {  // we had a response
        psychoJS.experiment.addData('welcome_key.rt', welcome_key.rt);
        psychoJS.experiment.addData('welcome_key.duration', welcome_key.duration);
        routineTimer.reset();
        }
    
    welcome_key.stop();
    // the Routine "Welcome" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}

function Block_LoopLoopBegin(Block_LoopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    Block_Loop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 4, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: undefined, name: 'Block_Loop'
    });
    psychoJS.experiment.addLoop(Block_Loop); // add the loop to the experiment
    currentLoop = Block_Loop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisBlock_Loop of Block_Loop) {
      snapshot = Block_Loop.getSnapshot();
      Block_LoopLoopScheduler.add(importConditions(snapshot));
      Block_LoopLoopScheduler.add(Block_InstructionRoutineBegin(snapshot));
      Block_LoopLoopScheduler.add(Block_InstructionRoutineEachFrame());
      Block_LoopLoopScheduler.add(Block_InstructionRoutineEnd(snapshot));
      const Trial_LoopLoopScheduler = new Scheduler(psychoJS);
      Block_LoopLoopScheduler.add(Trial_LoopLoopBegin(Trial_LoopLoopScheduler, snapshot));
      Block_LoopLoopScheduler.add(Trial_LoopLoopScheduler);
      Block_LoopLoopScheduler.add(Trial_LoopLoopEnd);
      Block_LoopLoopScheduler.add(Block_LoopLoopEndIteration(Block_LoopLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}

function Trial_LoopLoopBegin(Trial_LoopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    Trial_Loop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 6, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: undefined, name: 'Trial_Loop'
    });
    psychoJS.experiment.addLoop(Trial_Loop); // add the loop to the experiment
    currentLoop = Trial_Loop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisTrial_Loop of Trial_Loop) {
      snapshot = Trial_Loop.getSnapshot();
      Trial_LoopLoopScheduler.add(importConditions(snapshot));
      Trial_LoopLoopScheduler.add(trial_loopRoutineBegin(snapshot));
      Trial_LoopLoopScheduler.add(trial_loopRoutineEachFrame());
      Trial_LoopLoopScheduler.add(trial_loopRoutineEnd(snapshot));
      Trial_LoopLoopScheduler.add(FixationRoutineBegin(snapshot));
      Trial_LoopLoopScheduler.add(FixationRoutineEachFrame());
      Trial_LoopLoopScheduler.add(FixationRoutineEnd(snapshot));
      Trial_LoopLoopScheduler.add(Stroop_TrialRoutineBegin(snapshot));
      Trial_LoopLoopScheduler.add(Stroop_TrialRoutineEachFrame());
      Trial_LoopLoopScheduler.add(Stroop_TrialRoutineEnd(snapshot));
      Trial_LoopLoopScheduler.add(FeedbackRoutineBegin(snapshot));
      Trial_LoopLoopScheduler.add(FeedbackRoutineEachFrame());
      Trial_LoopLoopScheduler.add(FeedbackRoutineEnd(snapshot));
      Trial_LoopLoopScheduler.add(BlankRoutineBegin(snapshot));
      Trial_LoopLoopScheduler.add(BlankRoutineEachFrame());
      Trial_LoopLoopScheduler.add(BlankRoutineEnd(snapshot));
      Trial_LoopLoopScheduler.add(Trial_LoopLoopEndIteration(Trial_LoopLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}

async function Trial_LoopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(Trial_Loop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}

function Trial_LoopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}

async function Block_LoopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(Block_Loop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}

function Block_LoopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}

function Recall_LoopLoopBegin(Recall_LoopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    Recall_Loop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 6, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: undefined, name: 'Recall_Loop'
    });
    psychoJS.experiment.addLoop(Recall_Loop); // add the loop to the experiment
    currentLoop = Recall_Loop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisRecall_Loop of Recall_Loop) {
      snapshot = Recall_Loop.getSnapshot();
      Recall_LoopLoopScheduler.add(importConditions(snapshot));
      Recall_LoopLoopScheduler.add(recall_loopRoutineBegin(snapshot));
      Recall_LoopLoopScheduler.add(recall_loopRoutineEachFrame());
      Recall_LoopLoopScheduler.add(recall_loopRoutineEnd(snapshot));
      Recall_LoopLoopScheduler.add(Recall_TrialRoutineBegin(snapshot));
      Recall_LoopLoopScheduler.add(Recall_TrialRoutineEachFrame());
      Recall_LoopLoopScheduler.add(Recall_TrialRoutineEnd(snapshot));
      Recall_LoopLoopScheduler.add(Confidence_RatingRoutineBegin(snapshot));
      Recall_LoopLoopScheduler.add(Confidence_RatingRoutineEachFrame());
      Recall_LoopLoopScheduler.add(Confidence_RatingRoutineEnd(snapshot));
      Recall_LoopLoopScheduler.add(Recall_LoopLoopEndIteration(Recall_LoopLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}

async function Recall_LoopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(Recall_Loop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}

function Recall_LoopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}

function Block_InstructionRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Block_Instruction' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Block_InstructionClock.reset();
    routineTimer.reset();
    Block_InstructionMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from code
    current_block = blocks[block_loop.thisN];
    trial_counter = 0;
    block_correct = 0;
    block_total = 0;
    block_score_start = total_score;
    
    psychoJS.experiment.addData('Block_Instruction.started', globalClock.getTime());
    Block_InstructionMaxDuration = null
    // keep track of which components have finished
    Block_InstructionComponents = [];
    
    for (const thisComponent of Block_InstructionComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}

function Block_InstructionRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Block_Instruction' ---
    // get current time
    t = Block_InstructionClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of Block_InstructionComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}

function Block_InstructionRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Block_Instruction' ---
    for (const thisComponent of Block_InstructionComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('Block_Instruction.stopped', globalClock.getTime());
    // the Routine "Block_Instruction" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}

function trial_loopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'trial_loop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    trial_loopClock.reset();
    routineTimer.reset();
    trial_loopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from code_2
    current_trial = current_block["trials"][trial_loop.thisN];
    
    psychoJS.experiment.addData('trial_loop.started', globalClock.getTime());
    trial_loopMaxDuration = null
    // keep track of which components have finished
    trial_loopComponents = [];
    
    for (const thisComponent of trial_loopComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}

function trial_loopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'trial_loop' ---
    // get current time
    t = trial_loopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of trial_loopComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}

function trial_loopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'trial_loop' ---
    for (const thisComponent of trial_loopComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('trial_loop.stopped', globalClock.getTime());
    // the Routine "trial_loop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}

function FixationRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Fixation' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    FixationClock.reset(routineTimer.getTime());
    routineTimer.add(0.500000);
    FixationMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('Fixation.started', globalClock.getTime());
    FixationMaxDuration = null
    // keep track of which components have finished
    FixationComponents = [];
    FixationComponents.push(fixation_cross);
    
    for (const thisComponent of FixationComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}

function FixationRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Fixation' ---
    // get current time
    t = FixationClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *fixation_cross* updates
    if (t >= 0.0 && fixation_cross.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      fixation_cross.tStart = t;  // (not accounting for frame time here)
      fixation_cross.frameNStart = frameN;  // exact frame index
      
      fixation_cross.setAutoDraw(true);
    }
    
    
    // if fixation_cross is active this frame...
    if (fixation_cross.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 0.5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (fixation_cross.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      fixation_cross.tStop = t;  // not accounting for scr refresh
      fixation_cross.frameNStop = frameN;  // exact frame index
      // update status
      fixation_cross.status = PsychoJS.Status.FINISHED;
      fixation_cross.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of FixationComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}

function FixationRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Fixation' ---
    for (const thisComponent of FixationComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('Fixation.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (FixationMaxDurationReached) {
        FixationClock.add(FixationMaxDuration);
    } else {
        FixationClock.add(0.500000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}

function Stroop_TrialRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Stroop_Trial' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Stroop_TrialClock.reset(routineTimer.getTime());
    routineTimer.add(3.000000);
    Stroop_TrialMaxDurationReached = false;
    // update component parameters for each repeat
    face_stim.setImage(current_trial["face_image"]);
    stroop_text.setColor(new util.Color(current_trial['ink_color']));
    stroop_text.setText(current_trial["word"].toUpperCase());
    stroop_key.keys = undefined;
    stroop_key.rt = undefined;
    _stroop_key_allKeys = [];
    psychoJS.experiment.addData('Stroop_Trial.started', globalClock.getTime());
    Stroop_TrialMaxDuration = null
    // keep track of which components have finished
    Stroop_TrialComponents = [];
    Stroop_TrialComponents.push(face_stim);
    Stroop_TrialComponents.push(stroop_text);
    Stroop_TrialComponents.push(stroop_key);
    
    for (const thisComponent of Stroop_TrialComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}

function Stroop_TrialRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Stroop_Trial' ---
    // get current time
    t = Stroop_TrialClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *face_stim* updates
    if (t >= 0.0 && face_stim.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      face_stim.tStart = t;  // (not accounting for frame time here)
      face_stim.frameNStart = frameN;  // exact frame index
      
      face_stim.setAutoDraw(true);
    }
    
    
    // if face_stim is active this frame...
    if (face_stim.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 3.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (face_stim.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      face_stim.tStop = t;  // not accounting for scr refresh
      face_stim.frameNStop = frameN;  // exact frame index
      // update status
      face_stim.status = PsychoJS.Status.FINISHED;
      face_stim.setAutoDraw(false);
    }
    
    
    // *stroop_text* updates
    if (t >= 0.0 && stroop_text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      stroop_text.tStart = t;  // (not accounting for frame time here)
      stroop_text.frameNStart = frameN;  // exact frame index
      
      stroop_text.setAutoDraw(true);
    }
    
    
    // if stroop_text is active this frame...
    if (stroop_text.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 3.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (stroop_text.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      stroop_text.tStop = t;  // not accounting for scr refresh
      stroop_text.frameNStop = frameN;  // exact frame index
      // update status
      stroop_text.status = PsychoJS.Status.FINISHED;
      stroop_text.setAutoDraw(false);
    }
    
    
    // *stroop_key* updates
    if (t >= 0.0 && stroop_key.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      stroop_key.tStart = t;  // (not accounting for frame time here)
      stroop_key.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { stroop_key.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { stroop_key.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { stroop_key.clearEvents(); });
    }
    frameRemains = 0.0 + 3.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (stroop_key.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      stroop_key.tStop = t;  // not accounting for scr refresh
      stroop_key.frameNStop = frameN;  // exact frame index
      // update status
      stroop_key.status = PsychoJS.Status.FINISHED;
      frameRemains = 0.0 + 3.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (stroop_key.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        stroop_key.tStop = t;  // not accounting for scr refresh
        stroop_key.frameNStop = frameN;  // exact frame index
        // update status
        stroop_key.status = PsychoJS.Status.FINISHED;
        stroop_key.status = PsychoJS.Status.FINISHED;
          }
        
      }
      
      // if stroop_key is active this frame...
      if (stroop_key.status === PsychoJS.Status.STARTED) {
        let theseKeys = stroop_key.getKeys({
          keyList: typeof [['r','b','g','y']] === 'string' ? [[['r','b','g','y']]] : [['r','b','g','y']], 
          waitRelease: false
        });
        _stroop_key_allKeys = _stroop_key_allKeys.concat(theseKeys);
        if (_stroop_key_allKeys.length > 0) {
          stroop_key.keys = _stroop_key_allKeys[_stroop_key_allKeys.length - 1].name;  // just the last key pressed
          stroop_key.rt = _stroop_key_allKeys[_stroop_key_allKeys.length - 1].rt;
          stroop_key.duration = _stroop_key_allKeys[_stroop_key_allKeys.length - 1].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of Stroop_TrialComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  function Stroop_TrialRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'Stroop_Trial' ---
      for (const thisComponent of Stroop_TrialComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('Stroop_Trial.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(stroop_key.corr, level);
      }
      psychoJS.experiment.addData('stroop_key.keys', stroop_key.keys);
      if (typeof stroop_key.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('stroop_key.rt', stroop_key.rt);
          psychoJS.experiment.addData('stroop_key.duration', stroop_key.duration);
          routineTimer.reset();
          }
      
      stroop_key.stop();
      // Run 'End Routine' code from stroop_code
      var _pj;
      function _pj_snippets(container) {
          function in_es6(left, right) {
              if (((right instanceof Array) || ((typeof right) === "string"))) {
                  return (right.indexOf(left) > (- 1));
              } else {
                  if (((right instanceof Map) || (right instanceof Set) || (right instanceof WeakMap) || (right instanceof WeakSet))) {
                      return right.has(left);
                  } else {
                      return (left in right);
                  }
              }
          }
          container["in_es6"] = in_es6;
          return container;
      }
      _pj = {};
      _pj_snippets(_pj);
      response_key = stroop_key.keys;
      if ((response_key && _pj.in_es6(response_key, key_to_color))) {
          response_color = key_to_color[response_key];
          correct = (response_color === current_trial["correct_response"]);
      } else {
          correct = false;
      }
      block_total += 1;
      total_trials += 1;
      if (correct) {
          block_correct += 1;
          total_correct += 1;
      }
      if (correct) {
          points_change = current_block["correct_points"];
      } else {
          points_change = current_block["incorrect_points"];
      }
      total_score += points_change;
      face_color_pairs.push({"face_image": current_trial["face_image"], "ink_color": current_trial["ink_color"], "word": current_trial["word"]});
      psychoJS.experiment.addData("block_name", current_block["name"]);
      psychoJS.experiment.addData("condition_type", current_block["type"]);
      psychoJS.experiment.addData("magnitude", current_block["magnitude"]);
      psychoJS.experiment.addData("word", current_trial["word"]);
      psychoJS.experiment.addData("ink_color", current_trial["ink_color"]);
      psychoJS.experiment.addData("congruent", current_trial["congruent"]);
      psychoJS.experiment.addData("face_image", current_trial["face_image"]);
      psychoJS.experiment.addData("correct", correct);
      psychoJS.experiment.addData("points_change", points_change);
      psychoJS.experiment.addData("total_score", total_score);
      
      if (routineForceEnded) {
          routineTimer.reset();} else if (Stroop_TrialMaxDurationReached) {
          Stroop_TrialClock.add(Stroop_TrialMaxDuration);
      } else {
          Stroop_TrialClock.add(3.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  function FeedbackRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'Feedback' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      FeedbackClock.reset(routineTimer.getTime());
      routineTimer.add(1.000000);
      FeedbackMaxDurationReached = false;
      // update component parameters for each repeat
      // Run 'Begin Routine' code from feedback_code
      /* Syntax Error: Fix Python code */
      psychoJS.experiment.addData('Feedback.started', globalClock.getTime());
      FeedbackMaxDuration = null
      // keep track of which components have finished
      FeedbackComponents = [];
      FeedbackComponents.push(feedback_text);
      
      for (const thisComponent of FeedbackComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  function FeedbackRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'Feedback' ---
      // get current time
      t = FeedbackClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *feedback_text* updates
      if (t >= 0.0 && feedback_text.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        feedback_text.tStart = t;  // (not accounting for frame time here)
        feedback_text.frameNStart = frameN;  // exact frame index
        
        feedback_text.setAutoDraw(true);
      }
      
      
      // if feedback_text is active this frame...
      if (feedback_text.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (feedback_text.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        feedback_text.tStop = t;  // not accounting for scr refresh
        feedback_text.frameNStop = frameN;  // exact frame index
        // update status
        feedback_text.status = PsychoJS.Status.FINISHED;
        feedback_text.setAutoDraw(false);
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of FeedbackComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  function FeedbackRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'Feedback' ---
      for (const thisComponent of FeedbackComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('Feedback.stopped', globalClock.getTime());
      if (routineForceEnded) {
          routineTimer.reset();} else if (FeedbackMaxDurationReached) {
          FeedbackClock.add(FeedbackMaxDuration);
      } else {
          FeedbackClock.add(1.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  function BlankRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'Blank' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      BlankClock.reset(routineTimer.getTime());
      routineTimer.add(1.000000);
      BlankMaxDurationReached = false;
      // update component parameters for each repeat
      psychoJS.experiment.addData('Blank.started', globalClock.getTime());
      BlankMaxDuration = null
      // keep track of which components have finished
      BlankComponents = [];
      BlankComponents.push(blank_text_2);
      
      for (const thisComponent of BlankComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  function BlankRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'Blank' ---
      // get current time
      t = BlankClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *blank_text_2* updates
      if (t >= 0.0 && blank_text_2.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        blank_text_2.tStart = t;  // (not accounting for frame time here)
        blank_text_2.frameNStart = frameN;  // exact frame index
        
        blank_text_2.setAutoDraw(true);
      }
      
      
      // if blank_text_2 is active this frame...
      if (blank_text_2.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (blank_text_2.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        blank_text_2.tStop = t;  // not accounting for scr refresh
        blank_text_2.frameNStop = frameN;  // exact frame index
        // update status
        blank_text_2.status = PsychoJS.Status.FINISHED;
        blank_text_2.setAutoDraw(false);
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of BlankComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  function BlankRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'Blank' ---
      for (const thisComponent of BlankComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('Blank.stopped', globalClock.getTime());
      if (routineForceEnded) {
          routineTimer.reset();} else if (BlankMaxDurationReached) {
          BlankClock.add(BlankMaxDuration);
      } else {
          BlankClock.add(1.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  function Block_FeedbackRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'Block_Feedback' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      Block_FeedbackClock.reset();
      routineTimer.reset();
      Block_FeedbackMaxDurationReached = false;
      // update component parameters for each repeat
      block_feedback_key.keys = undefined;
      block_feedback_key.rt = undefined;
      _block_feedback_key_allKeys = [];
      // Run 'Begin Routine' code from block_feedback_code
      block_accuracy = ((block_total > 0) ? ((block_correct / block_total) * 100) : 0);
      block_score_change = (total_score - block_score_start);
      
      psychoJS.experiment.addData('Block_Feedback.started', globalClock.getTime());
      Block_FeedbackMaxDuration = null
      // keep track of which components have finished
      Block_FeedbackComponents = [];
      Block_FeedbackComponents.push(block_feedback_text);
      Block_FeedbackComponents.push(block_feedback_key);
      
      for (const thisComponent of Block_FeedbackComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  function Block_FeedbackRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'Block_Feedback' ---
      // get current time
      t = Block_FeedbackClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *block_feedback_text* updates
      if (t >= 0.0 && block_feedback_text.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        block_feedback_text.tStart = t;  // (not accounting for frame time here)
        block_feedback_text.frameNStart = frameN;  // exact frame index
        
        block_feedback_text.setAutoDraw(true);
      }
      
      
      // if block_feedback_text is active this frame...
      if (block_feedback_text.status === PsychoJS.Status.STARTED) {
      }
      
      
      // *block_feedback_key* updates
      if (t >= 0.0 && block_feedback_key.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        block_feedback_key.tStart = t;  // (not accounting for frame time here)
        block_feedback_key.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { block_feedback_key.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { block_feedback_key.start(); }); // start on screen flip
        psychoJS.window.callOnFlip(function() { block_feedback_key.clearEvents(); });
      }
      
      // if block_feedback_key is active this frame...
      if (block_feedback_key.status === PsychoJS.Status.STARTED) {
        let theseKeys = block_feedback_key.getKeys({
          keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
          waitRelease: false
        });
        _block_feedback_key_allKeys = _block_feedback_key_allKeys.concat(theseKeys);
        if (_block_feedback_key_allKeys.length > 0) {
          block_feedback_key.keys = _block_feedback_key_allKeys[_block_feedback_key_allKeys.length - 1].name;  // just the last key pressed
          block_feedback_key.rt = _block_feedback_key_allKeys[_block_feedback_key_allKeys.length - 1].rt;
          block_feedback_key.duration = _block_feedback_key_allKeys[_block_feedback_key_allKeys.length - 1].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of Block_FeedbackComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  function Block_FeedbackRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'Block_Feedback' ---
      for (const thisComponent of Block_FeedbackComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('Block_Feedback.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(block_feedback_key.corr, level);
      }
      psychoJS.experiment.addData('block_feedback_key.keys', block_feedback_key.keys);
      if (typeof block_feedback_key.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('block_feedback_key.rt', block_feedback_key.rt);
          psychoJS.experiment.addData('block_feedback_key.duration', block_feedback_key.duration);
          routineTimer.reset();
          }
      
      block_feedback_key.stop();
      // the Routine "Block_Feedback" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  function Memory_InstrurctionsRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'Memory_Instrurctions' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      Memory_InstrurctionsClock.reset();
      routineTimer.reset();
      Memory_InstrurctionsMaxDurationReached = false;
      // update component parameters for each repeat
      key_resp.keys = undefined;
      key_resp.rt = undefined;
      _key_resp_allKeys = [];
      // Run 'Begin Routine' code from code_3
      Math.random.shuffle(face_color_pairs);
      
      psychoJS.experiment.addData('Memory_Instrurctions.started', globalClock.getTime());
      Memory_InstrurctionsMaxDuration = null
      // keep track of which components have finished
      Memory_InstrurctionsComponents = [];
      Memory_InstrurctionsComponents.push(memory_instr_text_2);
      Memory_InstrurctionsComponents.push(key_resp);
      
      for (const thisComponent of Memory_InstrurctionsComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  function Memory_InstrurctionsRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'Memory_Instrurctions' ---
      // get current time
      t = Memory_InstrurctionsClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *memory_instr_text_2* updates
      if (t >= 0.0 && memory_instr_text_2.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        memory_instr_text_2.tStart = t;  // (not accounting for frame time here)
        memory_instr_text_2.frameNStart = frameN;  // exact frame index
        
        memory_instr_text_2.setAutoDraw(true);
      }
      
      
      // if memory_instr_text_2 is active this frame...
      if (memory_instr_text_2.status === PsychoJS.Status.STARTED) {
      }
      
      
      // *key_resp* updates
      if (t >= 0.0 && key_resp.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        key_resp.tStart = t;  // (not accounting for frame time here)
        key_resp.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { key_resp.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { key_resp.start(); }); // start on screen flip
        psychoJS.window.callOnFlip(function() { key_resp.clearEvents(); });
      }
      
      // if key_resp is active this frame...
      if (key_resp.status === PsychoJS.Status.STARTED) {
        let theseKeys = key_resp.getKeys({
          keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
          waitRelease: false
        });
        _key_resp_allKeys = _key_resp_allKeys.concat(theseKeys);
        if (_key_resp_allKeys.length > 0) {
          key_resp.keys = _key_resp_allKeys[_key_resp_allKeys.length - 1].name;  // just the last key pressed
          key_resp.rt = _key_resp_allKeys[_key_resp_allKeys.length - 1].rt;
          key_resp.duration = _key_resp_allKeys[_key_resp_allKeys.length - 1].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of Memory_InstrurctionsComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  function Memory_InstrurctionsRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'Memory_Instrurctions' ---
      for (const thisComponent of Memory_InstrurctionsComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('Memory_Instrurctions.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(key_resp.corr, level);
      }
      psychoJS.experiment.addData('key_resp.keys', key_resp.keys);
      if (typeof key_resp.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('key_resp.rt', key_resp.rt);
          psychoJS.experiment.addData('key_resp.duration', key_resp.duration);
          routineTimer.reset();
          }
      
      key_resp.stop();
      // the Routine "Memory_Instrurctions" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  function recall_loopRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'recall_loop' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      recall_loopClock.reset();
      routineTimer.reset();
      recall_loopMaxDurationReached = false;
      // update component parameters for each repeat
      // Run 'Begin Routine' code from code_4
      current_recall = face_color_pairs[recall_loop.thisN];
      
      psychoJS.experiment.addData('recall_loop.started', globalClock.getTime());
      recall_loopMaxDuration = null
      // keep track of which components have finished
      recall_loopComponents = [];
      
      for (const thisComponent of recall_loopComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  function recall_loopRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'recall_loop' ---
      // get current time
      t = recall_loopClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of recall_loopComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  function recall_loopRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'recall_loop' ---
      for (const thisComponent of recall_loopComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('recall_loop.stopped', globalClock.getTime());
      // the Routine "recall_loop" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  function Recall_TrialRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'Recall_Trial' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      Recall_TrialClock.reset();
      routineTimer.reset();
      Recall_TrialMaxDurationReached = false;
      // update component parameters for each repeat
      recall_face.setImage(current_recall["face_image"]);
      recall_key.keys = undefined;
      recall_key.rt = undefined;
      _recall_key_allKeys = [];
      psychoJS.experiment.addData('Recall_Trial.started', globalClock.getTime());
      Recall_TrialMaxDuration = null
      // keep track of which components have finished
      Recall_TrialComponents = [];
      Recall_TrialComponents.push(recall_face);
      Recall_TrialComponents.push(Recall_prompt);
      Recall_TrialComponents.push(recall_key);
      
      for (const thisComponent of Recall_TrialComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  function Recall_TrialRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'Recall_Trial' ---
      // get current time
      t = Recall_TrialClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *recall_face* updates
      if (t >= 0.0 && recall_face.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        recall_face.tStart = t;  // (not accounting for frame time here)
        recall_face.frameNStart = frameN;  // exact frame index
        
        recall_face.setAutoDraw(true);
      }
      
      
      // if recall_face is active this frame...
      if (recall_face.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 10 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (recall_face.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        recall_face.tStop = t;  // not accounting for scr refresh
        recall_face.frameNStop = frameN;  // exact frame index
        // update status
        recall_face.status = PsychoJS.Status.FINISHED;
        recall_face.setAutoDraw(false);
      }
      
      
      // *Recall_prompt* updates
      if (t >= 0.0 && Recall_prompt.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        Recall_prompt.tStart = t;  // (not accounting for frame time here)
        Recall_prompt.frameNStart = frameN;  // exact frame index
        
        Recall_prompt.setAutoDraw(true);
      }
      
      
      // if Recall_prompt is active this frame...
      if (Recall_prompt.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 10 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (Recall_prompt.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        Recall_prompt.tStop = t;  // not accounting for scr refresh
        Recall_prompt.frameNStop = frameN;  // exact frame index
        // update status
        Recall_prompt.status = PsychoJS.Status.FINISHED;
        Recall_prompt.setAutoDraw(false);
      }
      
      
      // *recall_key* updates
      if (t >= 0.0 && recall_key.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        recall_key.tStart = t;  // (not accounting for frame time here)
        recall_key.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { recall_key.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { recall_key.start(); }); // start on screen flip
      }
      
      // if recall_key is active this frame...
      if (recall_key.status === PsychoJS.Status.STARTED) {
        let theseKeys = recall_key.getKeys({
          keyList: typeof [['r','b','g','y']] === 'string' ? [[['r','b','g','y']]] : [['r','b','g','y']], 
          waitRelease: false
        });
        _recall_key_allKeys = _recall_key_allKeys.concat(theseKeys);
        if (_recall_key_allKeys.length > 0) {
          recall_key.keys = _recall_key_allKeys[0].name;  // just the first key pressed
          recall_key.rt = _recall_key_allKeys[0].rt;
          recall_key.duration = _recall_key_allKeys[0].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of Recall_TrialComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  function Recall_TrialRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'Recall_Trial' ---
      for (const thisComponent of Recall_TrialComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('Recall_Trial.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(recall_key.corr, level);
      }
      psychoJS.experiment.addData('recall_key.keys', recall_key.keys);
      if (typeof recall_key.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('recall_key.rt', recall_key.rt);
          psychoJS.experiment.addData('recall_key.duration', recall_key.duration);
          routineTimer.reset();
          }
      
      recall_key.stop();
      // Run 'End Routine' code from recall_code
      response_color = (recall_key.keys ? key_to_color.get(recall_key.keys[0], "none") : "none");
      recall_correct = (response_color === current_recall["ink_color"]);
      _last_recall_correct = recall_correct;
      _last_response_color = response_color;
      
      // the Routine "Recall_Trial" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  function Confidence_RatingRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'Confidence_Rating' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      Confidence_RatingClock.reset();
      routineTimer.reset();
      Confidence_RatingMaxDurationReached = false;
      // update component parameters for each repeat
      conf_key.keys = undefined;
      conf_key.rt = undefined;
      _conf_key_allKeys = [];
      psychoJS.experiment.addData('Confidence_Rating.started', globalClock.getTime());
      Confidence_RatingMaxDuration = null
      // keep track of which components have finished
      Confidence_RatingComponents = [];
      Confidence_RatingComponents.push(conf_scale);
      Confidence_RatingComponents.push(conf_key);
      Confidence_RatingComponents.push(text_2);
      
      for (const thisComponent of Confidence_RatingComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  function Confidence_RatingRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'Confidence_Rating' ---
      // get current time
      t = Confidence_RatingClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *conf_scale* updates
      if (t >= 0.0 && conf_scale.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        conf_scale.tStart = t;  // (not accounting for frame time here)
        conf_scale.frameNStart = frameN;  // exact frame index
        
        conf_scale.setAutoDraw(true);
      }
      
      
      // if conf_scale is active this frame...
      if (conf_scale.status === PsychoJS.Status.STARTED) {
      }
      
      
      // *conf_key* updates
      if (t >= 0.0 && conf_key.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        conf_key.tStart = t;  // (not accounting for frame time here)
        conf_key.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { conf_key.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { conf_key.start(); }); // start on screen flip
      }
      
      // if conf_key is active this frame...
      if (conf_key.status === PsychoJS.Status.STARTED) {
        let theseKeys = conf_key.getKeys({
          keyList: typeof [['1','2','3','4','5','6','7']] === 'string' ? [[['1','2','3','4','5','6','7']]] : [['1','2','3','4','5','6','7']], 
          waitRelease: false
        });
        _conf_key_allKeys = _conf_key_allKeys.concat(theseKeys);
        if (_conf_key_allKeys.length > 0) {
          conf_key.keys = _conf_key_allKeys[0].name;  // just the first key pressed
          conf_key.rt = _conf_key_allKeys[0].rt;
          conf_key.duration = _conf_key_allKeys[0].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      
      // *text_2* updates
      if (t >= 0.0 && text_2.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        text_2.tStart = t;  // (not accounting for frame time here)
        text_2.frameNStart = frameN;  // exact frame index
        
        text_2.setAutoDraw(true);
      }
      
      
      // if text_2 is active this frame...
      if (text_2.status === PsychoJS.Status.STARTED) {
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of Confidence_RatingComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  function Confidence_RatingRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'Confidence_Rating' ---
      for (const thisComponent of Confidence_RatingComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('Confidence_Rating.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(conf_key.corr, level);
      }
      psychoJS.experiment.addData('conf_key.keys', conf_key.keys);
      if (typeof conf_key.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('conf_key.rt', conf_key.rt);
          psychoJS.experiment.addData('conf_key.duration', conf_key.duration);
          routineTimer.reset();
          }
      
      conf_key.stop();
      // Run 'End Routine' code from conf_code
      confidence = (conf_key.keys ? Number.parseInt(conf_key.keys[0]) : 0);
      recall_data.push({"correct": _last_recall_correct, "confidence": confidence});
      psychoJS.experiment.addData("recall_face", current_recall["face_image"]);
      psychoJS.experiment.addData("recall_correct_color", current_recall["ink_color"]);
      psychoJS.experiment.addData("recall_word", current_recall["word"]);
      psychoJS.experiment.addData("recall_response_color", _last_response_color);
      psychoJS.experiment.addData("recall_correct", _last_recall_correct);
      psychoJS.experiment.addData("recall_confidence", confidence);
      
      // the Routine "Confidence_Rating" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  function Final_FeedbackRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'Final_Feedback' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      Final_FeedbackClock.reset();
      routineTimer.reset();
      Final_FeedbackMaxDurationReached = false;
      // update component parameters for each repeat
      final_key.keys = undefined;
      final_key.rt = undefined;
      _final_key_allKeys = [];
      // Run 'Begin Routine' code from final_code
      overall_accuracy = ((total_trials > 0) ? ((total_correct / total_trials) * 100) : 0);
      total_recall = recall_data.length;
      correct_recall = util.sum(function () {
          var _pj_a = [], _pj_b = recall_data;
          for (var _pj_c = 0, _pj_d = _pj_b.length; (_pj_c < _pj_d); _pj_c += 1) {
              var item = _pj_b[_pj_c];
              if (item["correct"]) {
                  _pj_a.push(1);
              }
          }
          return _pj_a;
      }
      .call(this));
      recall_accuracy = ((total_recall > 0) ? ((correct_recall / total_recall) * 100) : 0);
      average_confidence = ((total_recall > 0) ? (util.sum(function () {
          var _pj_a = [], _pj_b = recall_data;
          for (var _pj_c = 0, _pj_d = _pj_b.length; (_pj_c < _pj_d); _pj_c += 1) {
              var item = _pj_b[_pj_c];
              _pj_a.push(item["confidence"]);
          }
          return _pj_a;
      }
      .call(this)) / total_recall) : 0);
      final_msg = `EXPERIMENT COMPLETE!
      
      === STROOP TASK PERFORMANCE ===
      Overall Accuracy: ${total_correct}/${total_trials} (${util.pad(Number.parseFloat(overall_accuracy).toFixed(1), 1)}%)
      Final Score: ${total_score} points
      
      === MEMORY TEST PERFORMANCE ===
      Recall Accuracy: ${correct_recall}/${total_recall} (${util.pad(Number.parseFloat(recall_accuracy).toFixed(1), 1)}%)
      Average Confidence: ${util.pad(Number.parseFloat(average_confidence).toFixed(2), 1)} / 7
      
      Thank you for participating!
      
      Press SPACE to exit.`
      ;
      final_text.text = final_msg;
      
      psychoJS.experiment.addData('Final_Feedback.started', globalClock.getTime());
      Final_FeedbackMaxDuration = null
      // keep track of which components have finished
      Final_FeedbackComponents = [];
      Final_FeedbackComponents.push(final_text);
      Final_FeedbackComponents.push(final_key);
      
      for (const thisComponent of Final_FeedbackComponents)
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
      return Scheduler.Event.NEXT;
    }
  }
  
  function Final_FeedbackRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'Final_Feedback' ---
      // get current time
      t = Final_FeedbackClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *final_text* updates
      if (t >= 0.0 && final_text.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        final_text.tStart = t;  // (not accounting for frame time here)
        final_text.frameNStart = frameN;  // exact frame index
        
        final_text.setAutoDraw(true);
      }
      
      
      // if final_text is active this frame...
      if (final_text.status === PsychoJS.Status.STARTED) {
      }
      
      
      // *final_key* updates
      if (t >= 0.0 && final_key.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        final_key.tStart = t;  // (not accounting for frame time here)
        final_key.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { final_key.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { final_key.start(); }); // start on screen flip
      }
      
      // if final_key is active this frame...
      if (final_key.status === PsychoJS.Status.STARTED) {
        let theseKeys = final_key.getKeys({
          keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
          waitRelease: false
        });
        _final_key_allKeys = _final_key_allKeys.concat(theseKeys);
        if (_final_key_allKeys.length > 0) {
          final_key.keys = _final_key_allKeys[0].name;  // just the first key pressed
          final_key.rt = _final_key_allKeys[0].rt;
          final_key.duration = _final_key_allKeys[0].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      for (const thisComponent of Final_FeedbackComponents)
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
          break;
        }
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  function Final_FeedbackRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'Final_Feedback' ---
      for (const thisComponent of Final_FeedbackComponents) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      }
      psychoJS.experiment.addData('Final_Feedback.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(final_key.corr, level);
      }
      psychoJS.experiment.addData('final_key.keys', final_key.keys);
      if (typeof final_key.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('final_key.rt', final_key.rt);
          psychoJS.experiment.addData('final_key.duration', final_key.duration);
          routineTimer.reset();
          }
      
      final_key.stop();
      // the Routine "Final_Feedback" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  function importConditions(currentLoop) {
    return async function () {
      psychoJS.importAttributes(currentLoop.getCurrentTrial());
      return Scheduler.Event.NEXT;
      };
  }
  
  async function quitPsychoJS(message, isCompleted) {
    // Check for and save orphaned data
    if (psychoJS.experiment.isEntryEmpty()) {
      psychoJS.experiment.nextEntry();
    }
    psychoJS.window.close();
    psychoJS.quit({message: message, isCompleted: isCompleted});
    
    return Scheduler.Event.QUIT;
  }
