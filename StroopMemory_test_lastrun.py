#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2025.2.0),
    on Tue Oct 21 15:32:12 2025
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

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2025.2.0'
expName = 'StroopMemory_test'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': f"{randint(0, 999999):06.0f}",
    'session': '"001"',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = (1024, 768)
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='/Users/jasminbrummer/StroopMemory/StroopMemory_test_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('info')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=False, allowStencil=False,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "Setup_Code" ---
    text = visual.TextStim(win=win, name='text',
        text='Loading…',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from Setup_Code_2
    import random
    import os
    
    # Define colors
    colors = ['red', 'blue', 'green', 'yellow']
    key_to_color = {'r': 'red', 'b': 'blue', 'g': 'green', 'y': 'yellow'}
    
    # Block definitions (NO CSV needed!)
    blocks = [
        {
            'type': 'reward',
            'magnitude': 'high',
            'correct_points': 10,
            'incorrect_points': 0,
            'name': 'High Reward',
            'instruction': 'HIGH REWARD BLOCK\n\nYou can earn 10 points for each CORRECT response.\nIncorrect responses earn 0 points.\n\nPress SPACE to begin.'
        },
        {
            'type': 'reward',
            'magnitude': 'low',
            'correct_points': 2,
            'incorrect_points': 0,
            'name': 'Low Reward',
            'instruction': 'LOW REWARD BLOCK\n\nYou can earn 2 points for each CORRECT response.\nIncorrect responses earn 0 points.\n\nPress SPACE to begin.'
        },
        {
            'type': 'punishment',
            'magnitude': 'high',
            'correct_points': 0,
            'incorrect_points': -10,
            'name': 'High Punishment',
            'instruction': 'HIGH PUNISHMENT BLOCK\n\nYou will lose 10 points for each INCORRECT response.\nCorrect responses lose 0 points.\n\nPress SPACE to begin.'
        },
        {
            'type': 'punishment',
            'magnitude': 'low',
            'correct_points': 0,
            'incorrect_points': -2,
            'name': 'Low Punishment',
            'instruction': 'LOW PUNISHMENT BLOCK\n\nYou will lose 2 points for each INCORRECT response.\nCorrect responses lose 0 points.\n\nPress SPACE to begin.'
        }
    ]
    
    # Randomize block order
    random.shuffle(blocks)
    
    # Load face images
    face_folder = 'resources/faces'
    face_images = []
    for i in range(1, 25):
        face_images.append(f'{face_folder}/face{i}.jpg')
    
    random.shuffle(face_images)
    
    # Generate trials for each block
    face_index = 0
    for block in blocks:
        block['trials'] = []
        for i in range(6):
            word = random.choice(colors)
            ink_color = random.choice(colors)
            
            block['trials'].append({
                'word': word,
                'ink_color': ink_color,
                'congruent': word == ink_color,
                'correct_response': ink_color,
                'face_image': face_images[face_index]
            })
            face_index += 1
        random.shuffle(block['trials'])
    
    # Initialize global variables
    total_score = 0
    total_correct = 0
    total_trials = 0
    face_color_pairs = []
    recall_data = []
    
    
    
    # --- Initialize components for Routine "Welcome" ---
    Welcome_Text = visual.TextStim(win=win, name='Welcome_Text',
        text='\n\nYou will see color words presented in colored ink, along with a face image.\n\nYour task: Press the key corresponding to the INK COLOR, not the word.\n\nKeys:\nR = Red, B = Blue, G = Green, Y = Yellow\n\nYou have 3 seconds to respond.\n\nThe experiment has 4 blocks with different point systems.\nYou will earn or lose points based on your performance.\n\nIMPORTANT: Try to remember which face goes with which INK COLOR.\nYou will be tested on this later.\n\nPress SPACE to begin.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    welcome_key = keyboard.Keyboard(deviceName='defaultKeyboard')
    
    # --- Initialize components for Routine "Block_Instruction" ---
    
    # --- Initialize components for Routine "trial_loop" ---
    
    # --- Initialize components for Routine "Fixation" ---
    fixation_cross = visual.TextStim(win=win, name='fixation_cross',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "Stroop_Trial" ---
    face_stim = visual.ImageStim(
        win=win,
        name='face_stim', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(0.5, 0.5),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    stroop_text = visual.TextStim(win=win, name='stroop_text',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    stroop_key = keyboard.Keyboard(deviceName='defaultKeyboard')
    
    # --- Initialize components for Routine "Feedback" ---
    feedback_text = visual.TextStim(win=win, name='feedback_text',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "Blank" ---
    blank_text_2 = visual.TextStim(win=win, name='blank_text_2',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "Block_Feedback" ---
    block_feedback_text = visual.TextStim(win=win, name='block_feedback_text',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    block_feedback_key = keyboard.Keyboard(deviceName='defaultKeyboard')
    
    # --- Initialize components for Routine "Memory_Instrurctions" ---
    memory_instr_text_2 = visual.TextStim(win=win, name='memory_instr_text_2',
        text='MEMORY TEST\n\nYou will now see the faces again.\n\nFor each face, press the key for the INK COLOR that appeared with it.\n(Same keys as before: R, B, G, Y)\n\nThen rate your confidence from 1 to 7.\n\nPress SPACE to begin.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp = keyboard.Keyboard(deviceName='defaultKeyboard')
    
    # --- Initialize components for Routine "recall_loop" ---
    
    # --- Initialize components for Routine "Recall_Trial" ---
    recall_face = visual.ImageStim(
        win=win,
        name='recall_face', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(0.5, 0.5),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    Recall_prompt = visual.TextStim(win=win, name='Recall_prompt',
        text='What INK COLOR appeared with this face?',
        font='Arial',
        pos=(0, -0.5), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    recall_key = keyboard.Keyboard(deviceName='defaultKeyboard')
    
    # --- Initialize components for Routine "Confidence_Rating" ---
    conf_scale = visual.TextStim(win=win, name='conf_scale',
        text='1    2    3    4    5    6    7',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    conf_key = keyboard.Keyboard(deviceName='defaultKeyboard')
    text_2 = visual.TextStim(win=win, name='text_2',
        text='How confident are you? (1=not at all, 7=very confident)',
        font='Arial',
        pos=(0, 0.5), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    
    # --- Initialize components for Routine "Final_Feedback" ---
    final_text = visual.TextStim(win=win, name='final_text',
        text='Any text\n\nincluding line breaks',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    final_key = keyboard.Keyboard(deviceName='defaultKeyboard')
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "Setup_Code" ---
    # create an object to store info about Routine Setup_Code
    Setup_Code = data.Routine(
        name='Setup_Code',
        components=[text],
    )
    Setup_Code.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for Setup_Code
    Setup_Code.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Setup_Code.tStart = globalClock.getTime(format='float')
    Setup_Code.status = STARTED
    thisExp.addData('Setup_Code.started', Setup_Code.tStart)
    Setup_Code.maxDuration = None
    # keep track of which components have finished
    Setup_CodeComponents = Setup_Code.components
    for thisComponent in Setup_Code.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Setup_Code" ---
    thisExp.currentRoutine = Setup_Code
    Setup_Code.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 1.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text* updates
        
        # if text is starting this frame...
        if text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text.frameNStart = frameN  # exact frame index
            text.tStart = t  # local t and not account for scr refresh
            text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text.started')
            # update status
            text.status = STARTED
            text.setAutoDraw(True)
        
        # if text is active this frame...
        if text.status == STARTED:
            # update params
            pass
        
        # if text is stopping this frame...
        if text.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                text.tStop = t  # not accounting for scr refresh
                text.tStopRefresh = tThisFlipGlobal  # on global time
                text.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text.stopped')
                # update status
                text.status = FINISHED
                text.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Setup_Code,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            Setup_Code.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if Setup_Code.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in Setup_Code.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Setup_Code" ---
    for thisComponent in Setup_Code.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Setup_Code
    Setup_Code.tStop = globalClock.getTime(format='float')
    Setup_Code.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Setup_Code.stopped', Setup_Code.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if Setup_Code.maxDurationReached:
        routineTimer.addTime(-Setup_Code.maxDuration)
    elif Setup_Code.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-1.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "Welcome" ---
    # create an object to store info about Routine Welcome
    Welcome = data.Routine(
        name='Welcome',
        components=[Welcome_Text, welcome_key],
    )
    Welcome.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for welcome_key
    welcome_key.keys = []
    welcome_key.rt = []
    _welcome_key_allKeys = []
    # store start times for Welcome
    Welcome.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Welcome.tStart = globalClock.getTime(format='float')
    Welcome.status = STARTED
    thisExp.addData('Welcome.started', Welcome.tStart)
    Welcome.maxDuration = None
    # keep track of which components have finished
    WelcomeComponents = Welcome.components
    for thisComponent in Welcome.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Welcome" ---
    thisExp.currentRoutine = Welcome
    Welcome.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *Welcome_Text* updates
        
        # if Welcome_Text is starting this frame...
        if Welcome_Text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Welcome_Text.frameNStart = frameN  # exact frame index
            Welcome_Text.tStart = t  # local t and not account for scr refresh
            Welcome_Text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Welcome_Text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Welcome_Text.started')
            # update status
            Welcome_Text.status = STARTED
            Welcome_Text.setAutoDraw(True)
        
        # if Welcome_Text is active this frame...
        if Welcome_Text.status == STARTED:
            # update params
            pass
        
        # *welcome_key* updates
        waitOnFlip = False
        
        # if welcome_key is starting this frame...
        if welcome_key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            welcome_key.frameNStart = frameN  # exact frame index
            welcome_key.tStart = t  # local t and not account for scr refresh
            welcome_key.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(welcome_key, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'welcome_key.started')
            # update status
            welcome_key.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(welcome_key.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(welcome_key.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if welcome_key.status == STARTED and not waitOnFlip:
            theseKeys = welcome_key.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _welcome_key_allKeys.extend(theseKeys)
            if len(_welcome_key_allKeys):
                welcome_key.keys = _welcome_key_allKeys[-1].name  # just the last key pressed
                welcome_key.rt = _welcome_key_allKeys[-1].rt
                welcome_key.duration = _welcome_key_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Welcome,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            Welcome.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if Welcome.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in Welcome.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Welcome" ---
    for thisComponent in Welcome.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Welcome
    Welcome.tStop = globalClock.getTime(format='float')
    Welcome.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Welcome.stopped', Welcome.tStop)
    # check responses
    if welcome_key.keys in ['', [], None]:  # No response was made
        welcome_key.keys = None
    thisExp.addData('welcome_key.keys',welcome_key.keys)
    if welcome_key.keys != None:  # we had a response
        thisExp.addData('welcome_key.rt', welcome_key.rt)
        thisExp.addData('welcome_key.duration', welcome_key.duration)
    thisExp.nextEntry()
    # the Routine "Welcome" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    Block_Loop = data.TrialHandler2(
        name='Block_Loop',
        nReps=4.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(Block_Loop)  # add the loop to the experiment
    thisBlock_Loop = Block_Loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisBlock_Loop.rgb)
    if thisBlock_Loop != None:
        for paramName in thisBlock_Loop:
            globals()[paramName] = thisBlock_Loop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisBlock_Loop in Block_Loop:
        Block_Loop.status = STARTED
        if hasattr(thisBlock_Loop, 'status'):
            thisBlock_Loop.status = STARTED
        currentLoop = Block_Loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisBlock_Loop.rgb)
        if thisBlock_Loop != None:
            for paramName in thisBlock_Loop:
                globals()[paramName] = thisBlock_Loop[paramName]
        
        # --- Prepare to start Routine "Block_Instruction" ---
        # create an object to store info about Routine Block_Instruction
        Block_Instruction = data.Routine(
            name='Block_Instruction',
            components=[],
        )
        Block_Instruction.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code
        # Set current block
        current_block = blocks[block_loop.thisN]
        trial_counter = 0
        block_correct = 0
        block_total = 0
        block_score_start = total_score
        # store start times for Block_Instruction
        Block_Instruction.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        Block_Instruction.tStart = globalClock.getTime(format='float')
        Block_Instruction.status = STARTED
        thisExp.addData('Block_Instruction.started', Block_Instruction.tStart)
        Block_Instruction.maxDuration = None
        # keep track of which components have finished
        Block_InstructionComponents = Block_Instruction.components
        for thisComponent in Block_Instruction.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "Block_Instruction" ---
        thisExp.currentRoutine = Block_Instruction
        Block_Instruction.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisBlock_Loop, 'status') and thisBlock_Loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=Block_Instruction,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                Block_Instruction.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if Block_Instruction.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in Block_Instruction.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "Block_Instruction" ---
        for thisComponent in Block_Instruction.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for Block_Instruction
        Block_Instruction.tStop = globalClock.getTime(format='float')
        Block_Instruction.tStopRefresh = tThisFlipGlobal
        thisExp.addData('Block_Instruction.stopped', Block_Instruction.tStop)
        # the Routine "Block_Instruction" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # set up handler to look after randomisation of conditions etc
        Trial_Loop = data.TrialHandler2(
            name='Trial_Loop',
            nReps=6.0, 
            method='sequential', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=[None], 
            seed=None, 
            isTrials=True, 
        )
        thisExp.addLoop(Trial_Loop)  # add the loop to the experiment
        thisTrial_Loop = Trial_Loop.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_Loop.rgb)
        if thisTrial_Loop != None:
            for paramName in thisTrial_Loop:
                globals()[paramName] = thisTrial_Loop[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisTrial_Loop in Trial_Loop:
            Trial_Loop.status = STARTED
            if hasattr(thisTrial_Loop, 'status'):
                thisTrial_Loop.status = STARTED
            currentLoop = Trial_Loop
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisTrial_Loop.rgb)
            if thisTrial_Loop != None:
                for paramName in thisTrial_Loop:
                    globals()[paramName] = thisTrial_Loop[paramName]
            
            # --- Prepare to start Routine "trial_loop" ---
            # create an object to store info about Routine trial_loop
            trial_loop = data.Routine(
                name='trial_loop',
                components=[],
            )
            trial_loop.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from code_2
            # Set current trial
            current_trial = current_block['trials'][trial_loop.thisN]
            # store start times for trial_loop
            trial_loop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            trial_loop.tStart = globalClock.getTime(format='float')
            trial_loop.status = STARTED
            thisExp.addData('trial_loop.started', trial_loop.tStart)
            trial_loop.maxDuration = None
            # keep track of which components have finished
            trial_loopComponents = trial_loop.components
            for thisComponent in trial_loop.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "trial_loop" ---
            thisExp.currentRoutine = trial_loop
            trial_loop.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisTrial_Loop, 'status') and thisTrial_Loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=trial_loop,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    trial_loop.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if trial_loop.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in trial_loop.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "trial_loop" ---
            for thisComponent in trial_loop.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for trial_loop
            trial_loop.tStop = globalClock.getTime(format='float')
            trial_loop.tStopRefresh = tThisFlipGlobal
            thisExp.addData('trial_loop.stopped', trial_loop.tStop)
            # the Routine "trial_loop" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "Fixation" ---
            # create an object to store info about Routine Fixation
            Fixation = data.Routine(
                name='Fixation',
                components=[fixation_cross],
            )
            Fixation.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # store start times for Fixation
            Fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            Fixation.tStart = globalClock.getTime(format='float')
            Fixation.status = STARTED
            thisExp.addData('Fixation.started', Fixation.tStart)
            Fixation.maxDuration = None
            # keep track of which components have finished
            FixationComponents = Fixation.components
            for thisComponent in Fixation.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "Fixation" ---
            thisExp.currentRoutine = Fixation
            Fixation.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 0.5:
                # if trial has changed, end Routine now
                if hasattr(thisTrial_Loop, 'status') and thisTrial_Loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *fixation_cross* updates
                
                # if fixation_cross is starting this frame...
                if fixation_cross.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    fixation_cross.frameNStart = frameN  # exact frame index
                    fixation_cross.tStart = t  # local t and not account for scr refresh
                    fixation_cross.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(fixation_cross, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixation_cross.started')
                    # update status
                    fixation_cross.status = STARTED
                    fixation_cross.setAutoDraw(True)
                
                # if fixation_cross is active this frame...
                if fixation_cross.status == STARTED:
                    # update params
                    pass
                
                # if fixation_cross is stopping this frame...
                if fixation_cross.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > fixation_cross.tStartRefresh + 0.5-frameTolerance:
                        # keep track of stop time/frame for later
                        fixation_cross.tStop = t  # not accounting for scr refresh
                        fixation_cross.tStopRefresh = tThisFlipGlobal  # on global time
                        fixation_cross.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'fixation_cross.stopped')
                        # update status
                        fixation_cross.status = FINISHED
                        fixation_cross.setAutoDraw(False)
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=Fixation,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    Fixation.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if Fixation.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in Fixation.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "Fixation" ---
            for thisComponent in Fixation.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for Fixation
            Fixation.tStop = globalClock.getTime(format='float')
            Fixation.tStopRefresh = tThisFlipGlobal
            thisExp.addData('Fixation.stopped', Fixation.tStop)
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if Fixation.maxDurationReached:
                routineTimer.addTime(-Fixation.maxDuration)
            elif Fixation.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-0.500000)
            
            # --- Prepare to start Routine "Stroop_Trial" ---
            # create an object to store info about Routine Stroop_Trial
            Stroop_Trial = data.Routine(
                name='Stroop_Trial',
                components=[face_stim, stroop_text, stroop_key],
            )
            Stroop_Trial.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            face_stim.setImage(current_trial['face_image'])
            stroop_text.setColor(current_trial['ink_color'], colorSpace='rgb')
            stroop_text.setText(current_trial['word'].upper())
            # create starting attributes for stroop_key
            stroop_key.keys = []
            stroop_key.rt = []
            _stroop_key_allKeys = []
            # store start times for Stroop_Trial
            Stroop_Trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            Stroop_Trial.tStart = globalClock.getTime(format='float')
            Stroop_Trial.status = STARTED
            thisExp.addData('Stroop_Trial.started', Stroop_Trial.tStart)
            Stroop_Trial.maxDuration = None
            # keep track of which components have finished
            Stroop_TrialComponents = Stroop_Trial.components
            for thisComponent in Stroop_Trial.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "Stroop_Trial" ---
            thisExp.currentRoutine = Stroop_Trial
            Stroop_Trial.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 3.0:
                # if trial has changed, end Routine now
                if hasattr(thisTrial_Loop, 'status') and thisTrial_Loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *face_stim* updates
                
                # if face_stim is starting this frame...
                if face_stim.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    face_stim.frameNStart = frameN  # exact frame index
                    face_stim.tStart = t  # local t and not account for scr refresh
                    face_stim.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(face_stim, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'face_stim.started')
                    # update status
                    face_stim.status = STARTED
                    face_stim.setAutoDraw(True)
                
                # if face_stim is active this frame...
                if face_stim.status == STARTED:
                    # update params
                    pass
                
                # if face_stim is stopping this frame...
                if face_stim.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > face_stim.tStartRefresh + 3.0-frameTolerance:
                        # keep track of stop time/frame for later
                        face_stim.tStop = t  # not accounting for scr refresh
                        face_stim.tStopRefresh = tThisFlipGlobal  # on global time
                        face_stim.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'face_stim.stopped')
                        # update status
                        face_stim.status = FINISHED
                        face_stim.setAutoDraw(False)
                
                # *stroop_text* updates
                
                # if stroop_text is starting this frame...
                if stroop_text.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    stroop_text.frameNStart = frameN  # exact frame index
                    stroop_text.tStart = t  # local t and not account for scr refresh
                    stroop_text.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(stroop_text, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    stroop_text.status = STARTED
                    stroop_text.setAutoDraw(True)
                
                # if stroop_text is active this frame...
                if stroop_text.status == STARTED:
                    # update params
                    pass
                
                # if stroop_text is stopping this frame...
                if stroop_text.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > stroop_text.tStartRefresh + 3.0-frameTolerance:
                        # keep track of stop time/frame for later
                        stroop_text.tStop = t  # not accounting for scr refresh
                        stroop_text.tStopRefresh = tThisFlipGlobal  # on global time
                        stroop_text.frameNStop = frameN  # exact frame index
                        # update status
                        stroop_text.status = FINISHED
                        stroop_text.setAutoDraw(False)
                
                # *stroop_key* updates
                waitOnFlip = False
                
                # if stroop_key is starting this frame...
                if stroop_key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    stroop_key.frameNStart = frameN  # exact frame index
                    stroop_key.tStart = t  # local t and not account for scr refresh
                    stroop_key.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(stroop_key, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'stroop_key.started')
                    # update status
                    stroop_key.status = STARTED
                    # keyboard checking is just starting
                    waitOnFlip = True
                    win.callOnFlip(stroop_key.clock.reset)  # t=0 on next screen flip
                    win.callOnFlip(stroop_key.clearEvents, eventType='keyboard')  # clear events on next screen flip
                
                # if stroop_key is stopping this frame...
                if stroop_key.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > stroop_key.tStartRefresh + 3.0-frameTolerance:
                        # keep track of stop time/frame for later
                        stroop_key.tStop = t  # not accounting for scr refresh
                        stroop_key.tStopRefresh = tThisFlipGlobal  # on global time
                        stroop_key.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'stroop_key.stopped')
                        # update status
                        stroop_key.status = FINISHED
                        stroop_key.status = FINISHED
                if stroop_key.status == STARTED and not waitOnFlip:
                    theseKeys = stroop_key.getKeys(keyList=['r','b','g','y'], ignoreKeys=["escape"], waitRelease=False)
                    _stroop_key_allKeys.extend(theseKeys)
                    if len(_stroop_key_allKeys):
                        stroop_key.keys = _stroop_key_allKeys[-1].name  # just the last key pressed
                        stroop_key.rt = _stroop_key_allKeys[-1].rt
                        stroop_key.duration = _stroop_key_allKeys[-1].duration
                        # a response ends the routine
                        continueRoutine = False
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=Stroop_Trial,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    Stroop_Trial.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if Stroop_Trial.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in Stroop_Trial.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "Stroop_Trial" ---
            for thisComponent in Stroop_Trial.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for Stroop_Trial
            Stroop_Trial.tStop = globalClock.getTime(format='float')
            Stroop_Trial.tStopRefresh = tThisFlipGlobal
            thisExp.addData('Stroop_Trial.stopped', Stroop_Trial.tStop)
            # check responses
            if stroop_key.keys in ['', [], None]:  # No response was made
                stroop_key.keys = None
            Trial_Loop.addData('stroop_key.keys',stroop_key.keys)
            if stroop_key.keys != None:  # we had a response
                Trial_Loop.addData('stroop_key.rt', stroop_key.rt)
                Trial_Loop.addData('stroop_key.duration', stroop_key.duration)
            # Run 'End Routine' code from stroop_code
            # Determine accuracy
            response_key = stroop_key.keys
            if response_key and response_key in key_to_color:
                response_color = key_to_color[response_key]
                correct = (response_color == current_trial['correct_response'])
            else:
                correct = False
            
            # Update statistics
            block_total += 1
            total_trials += 1
            if correct:
                block_correct += 1
                total_correct += 1
            
            # Calculate points
            if correct:
                points_change = current_block['correct_points']
            else:
                points_change = current_block['incorrect_points']
            
            total_score += points_change
            
            # Store for recall
            face_color_pairs.append({
                'face_image': current_trial['face_image'],
                'ink_color': current_trial['ink_color'],
                'word': current_trial['word']
            })
            
            # Save data
            thisExp.addData('block_name', current_block['name'])
            thisExp.addData('condition_type', current_block['type'])
            thisExp.addData('magnitude', current_block['magnitude'])
            thisExp.addData('word', current_trial['word'])
            thisExp.addData('ink_color', current_trial['ink_color'])
            thisExp.addData('congruent', current_trial['congruent'])
            thisExp.addData('face_image', current_trial['face_image'])
            thisExp.addData('correct', correct)
            thisExp.addData('points_change', points_change)
            thisExp.addData('total_score', total_score)
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if Stroop_Trial.maxDurationReached:
                routineTimer.addTime(-Stroop_Trial.maxDuration)
            elif Stroop_Trial.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-3.000000)
            
            # --- Prepare to start Routine "Feedback" ---
            # create an object to store info about Routine Feedback
            Feedback = data.Routine(
                name='Feedback',
                components=[feedback_text],
            )
            Feedback.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from feedback_code
            if correct:
                feedback_msg = f"Correct! {points_change:+d} points\nTotal Score: {total_score}"
                feedback_col = 'green'
            else:
                feedback_msg = f"Incorrect! {points_change:+d} points\nTotal Score: {total_score}"
                feedback_col = 'red'
            
            feedback_text.text = feedback_msg
            feedback_text.color = feedback_col
            
            
            # store start times for Feedback
            Feedback.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            Feedback.tStart = globalClock.getTime(format='float')
            Feedback.status = STARTED
            thisExp.addData('Feedback.started', Feedback.tStart)
            Feedback.maxDuration = None
            # keep track of which components have finished
            FeedbackComponents = Feedback.components
            for thisComponent in Feedback.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "Feedback" ---
            thisExp.currentRoutine = Feedback
            Feedback.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 1.0:
                # if trial has changed, end Routine now
                if hasattr(thisTrial_Loop, 'status') and thisTrial_Loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *feedback_text* updates
                
                # if feedback_text is starting this frame...
                if feedback_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    feedback_text.frameNStart = frameN  # exact frame index
                    feedback_text.tStart = t  # local t and not account for scr refresh
                    feedback_text.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(feedback_text, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'feedback_text.started')
                    # update status
                    feedback_text.status = STARTED
                    feedback_text.setAutoDraw(True)
                
                # if feedback_text is active this frame...
                if feedback_text.status == STARTED:
                    # update params
                    pass
                
                # if feedback_text is stopping this frame...
                if feedback_text.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > feedback_text.tStartRefresh + 1.0-frameTolerance:
                        # keep track of stop time/frame for later
                        feedback_text.tStop = t  # not accounting for scr refresh
                        feedback_text.tStopRefresh = tThisFlipGlobal  # on global time
                        feedback_text.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'feedback_text.stopped')
                        # update status
                        feedback_text.status = FINISHED
                        feedback_text.setAutoDraw(False)
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=Feedback,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    Feedback.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if Feedback.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in Feedback.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "Feedback" ---
            for thisComponent in Feedback.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for Feedback
            Feedback.tStop = globalClock.getTime(format='float')
            Feedback.tStopRefresh = tThisFlipGlobal
            thisExp.addData('Feedback.stopped', Feedback.tStop)
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if Feedback.maxDurationReached:
                routineTimer.addTime(-Feedback.maxDuration)
            elif Feedback.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-1.000000)
            
            # --- Prepare to start Routine "Blank" ---
            # create an object to store info about Routine Blank
            Blank = data.Routine(
                name='Blank',
                components=[blank_text_2],
            )
            Blank.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # store start times for Blank
            Blank.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            Blank.tStart = globalClock.getTime(format='float')
            Blank.status = STARTED
            thisExp.addData('Blank.started', Blank.tStart)
            Blank.maxDuration = None
            # keep track of which components have finished
            BlankComponents = Blank.components
            for thisComponent in Blank.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "Blank" ---
            thisExp.currentRoutine = Blank
            Blank.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 1.0:
                # if trial has changed, end Routine now
                if hasattr(thisTrial_Loop, 'status') and thisTrial_Loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *blank_text_2* updates
                
                # if blank_text_2 is starting this frame...
                if blank_text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    blank_text_2.frameNStart = frameN  # exact frame index
                    blank_text_2.tStart = t  # local t and not account for scr refresh
                    blank_text_2.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(blank_text_2, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'blank_text_2.started')
                    # update status
                    blank_text_2.status = STARTED
                    blank_text_2.setAutoDraw(True)
                
                # if blank_text_2 is active this frame...
                if blank_text_2.status == STARTED:
                    # update params
                    pass
                
                # if blank_text_2 is stopping this frame...
                if blank_text_2.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > blank_text_2.tStartRefresh + 1.0-frameTolerance:
                        # keep track of stop time/frame for later
                        blank_text_2.tStop = t  # not accounting for scr refresh
                        blank_text_2.tStopRefresh = tThisFlipGlobal  # on global time
                        blank_text_2.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'blank_text_2.stopped')
                        # update status
                        blank_text_2.status = FINISHED
                        blank_text_2.setAutoDraw(False)
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=Blank,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    Blank.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if Blank.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in Blank.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "Blank" ---
            for thisComponent in Blank.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for Blank
            Blank.tStop = globalClock.getTime(format='float')
            Blank.tStopRefresh = tThisFlipGlobal
            thisExp.addData('Blank.stopped', Blank.tStop)
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if Blank.maxDurationReached:
                routineTimer.addTime(-Blank.maxDuration)
            elif Blank.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-1.000000)
            # mark thisTrial_Loop as finished
            if hasattr(thisTrial_Loop, 'status'):
                thisTrial_Loop.status = FINISHED
            # if awaiting a pause, pause now
            if Trial_Loop.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                Trial_Loop.status = STARTED
            thisExp.nextEntry()
            
        # completed 6.0 repeats of 'Trial_Loop'
        Trial_Loop.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # mark thisBlock_Loop as finished
        if hasattr(thisBlock_Loop, 'status'):
            thisBlock_Loop.status = FINISHED
        # if awaiting a pause, pause now
        if Block_Loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            Block_Loop.status = STARTED
        thisExp.nextEntry()
        
    # completed 4.0 repeats of 'Block_Loop'
    Block_Loop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "Block_Feedback" ---
    # create an object to store info about Routine Block_Feedback
    Block_Feedback = data.Routine(
        name='Block_Feedback',
        components=[block_feedback_text, block_feedback_key],
    )
    Block_Feedback.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for block_feedback_key
    block_feedback_key.keys = []
    block_feedback_key.rt = []
    _block_feedback_key_allKeys = []
    # Run 'Begin Routine' code from block_feedback_code
    block_accuracy = (block_correct / block_total * 100) if block_total > 0 else 0
    block_score_change = total_score - block_score_start
    
    #block_feedback_msg = f"""BLOCK COMPLETE
    
    
    # store start times for Block_Feedback
    Block_Feedback.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Block_Feedback.tStart = globalClock.getTime(format='float')
    Block_Feedback.status = STARTED
    thisExp.addData('Block_Feedback.started', Block_Feedback.tStart)
    Block_Feedback.maxDuration = None
    # keep track of which components have finished
    Block_FeedbackComponents = Block_Feedback.components
    for thisComponent in Block_Feedback.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Block_Feedback" ---
    thisExp.currentRoutine = Block_Feedback
    Block_Feedback.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *block_feedback_text* updates
        
        # if block_feedback_text is starting this frame...
        if block_feedback_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            block_feedback_text.frameNStart = frameN  # exact frame index
            block_feedback_text.tStart = t  # local t and not account for scr refresh
            block_feedback_text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(block_feedback_text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'block_feedback_text.started')
            # update status
            block_feedback_text.status = STARTED
            block_feedback_text.setAutoDraw(True)
        
        # if block_feedback_text is active this frame...
        if block_feedback_text.status == STARTED:
            # update params
            pass
        
        # *block_feedback_key* updates
        waitOnFlip = False
        
        # if block_feedback_key is starting this frame...
        if block_feedback_key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            block_feedback_key.frameNStart = frameN  # exact frame index
            block_feedback_key.tStart = t  # local t and not account for scr refresh
            block_feedback_key.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(block_feedback_key, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'block_feedback_key.started')
            # update status
            block_feedback_key.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(block_feedback_key.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(block_feedback_key.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if block_feedback_key.status == STARTED and not waitOnFlip:
            theseKeys = block_feedback_key.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _block_feedback_key_allKeys.extend(theseKeys)
            if len(_block_feedback_key_allKeys):
                block_feedback_key.keys = _block_feedback_key_allKeys[-1].name  # just the last key pressed
                block_feedback_key.rt = _block_feedback_key_allKeys[-1].rt
                block_feedback_key.duration = _block_feedback_key_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Block_Feedback,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            Block_Feedback.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if Block_Feedback.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in Block_Feedback.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Block_Feedback" ---
    for thisComponent in Block_Feedback.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Block_Feedback
    Block_Feedback.tStop = globalClock.getTime(format='float')
    Block_Feedback.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Block_Feedback.stopped', Block_Feedback.tStop)
    # check responses
    if block_feedback_key.keys in ['', [], None]:  # No response was made
        block_feedback_key.keys = None
    thisExp.addData('block_feedback_key.keys',block_feedback_key.keys)
    if block_feedback_key.keys != None:  # we had a response
        thisExp.addData('block_feedback_key.rt', block_feedback_key.rt)
        thisExp.addData('block_feedback_key.duration', block_feedback_key.duration)
    thisExp.nextEntry()
    # the Routine "Block_Feedback" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "Memory_Instrurctions" ---
    # create an object to store info about Routine Memory_Instrurctions
    Memory_Instrurctions = data.Routine(
        name='Memory_Instrurctions',
        components=[memory_instr_text_2, key_resp],
    )
    Memory_Instrurctions.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for key_resp
    key_resp.keys = []
    key_resp.rt = []
    _key_resp_allKeys = []
    # Run 'Begin Routine' code from code_3
    # Shuffle recall trials
    random.shuffle(face_color_pairs)
    # store start times for Memory_Instrurctions
    Memory_Instrurctions.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Memory_Instrurctions.tStart = globalClock.getTime(format='float')
    Memory_Instrurctions.status = STARTED
    thisExp.addData('Memory_Instrurctions.started', Memory_Instrurctions.tStart)
    Memory_Instrurctions.maxDuration = None
    # keep track of which components have finished
    Memory_InstrurctionsComponents = Memory_Instrurctions.components
    for thisComponent in Memory_Instrurctions.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Memory_Instrurctions" ---
    thisExp.currentRoutine = Memory_Instrurctions
    Memory_Instrurctions.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *memory_instr_text_2* updates
        
        # if memory_instr_text_2 is starting this frame...
        if memory_instr_text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            memory_instr_text_2.frameNStart = frameN  # exact frame index
            memory_instr_text_2.tStart = t  # local t and not account for scr refresh
            memory_instr_text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(memory_instr_text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'memory_instr_text_2.started')
            # update status
            memory_instr_text_2.status = STARTED
            memory_instr_text_2.setAutoDraw(True)
        
        # if memory_instr_text_2 is active this frame...
        if memory_instr_text_2.status == STARTED:
            # update params
            pass
        
        # *key_resp* updates
        waitOnFlip = False
        
        # if key_resp is starting this frame...
        if key_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            key_resp.frameNStart = frameN  # exact frame index
            key_resp.tStart = t  # local t and not account for scr refresh
            key_resp.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(key_resp, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'key_resp.started')
            # update status
            key_resp.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(key_resp.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if key_resp.status == STARTED and not waitOnFlip:
            theseKeys = key_resp.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _key_resp_allKeys.extend(theseKeys)
            if len(_key_resp_allKeys):
                key_resp.keys = _key_resp_allKeys[-1].name  # just the last key pressed
                key_resp.rt = _key_resp_allKeys[-1].rt
                key_resp.duration = _key_resp_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Memory_Instrurctions,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            Memory_Instrurctions.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if Memory_Instrurctions.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in Memory_Instrurctions.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Memory_Instrurctions" ---
    for thisComponent in Memory_Instrurctions.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Memory_Instrurctions
    Memory_Instrurctions.tStop = globalClock.getTime(format='float')
    Memory_Instrurctions.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Memory_Instrurctions.stopped', Memory_Instrurctions.tStop)
    # check responses
    if key_resp.keys in ['', [], None]:  # No response was made
        key_resp.keys = None
    thisExp.addData('key_resp.keys',key_resp.keys)
    if key_resp.keys != None:  # we had a response
        thisExp.addData('key_resp.rt', key_resp.rt)
        thisExp.addData('key_resp.duration', key_resp.duration)
    thisExp.nextEntry()
    # the Routine "Memory_Instrurctions" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    Recall_Loop = data.TrialHandler2(
        name='Recall_Loop',
        nReps=6.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(Recall_Loop)  # add the loop to the experiment
    thisRecall_Loop = Recall_Loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisRecall_Loop.rgb)
    if thisRecall_Loop != None:
        for paramName in thisRecall_Loop:
            globals()[paramName] = thisRecall_Loop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisRecall_Loop in Recall_Loop:
        Recall_Loop.status = STARTED
        if hasattr(thisRecall_Loop, 'status'):
            thisRecall_Loop.status = STARTED
        currentLoop = Recall_Loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisRecall_Loop.rgb)
        if thisRecall_Loop != None:
            for paramName in thisRecall_Loop:
                globals()[paramName] = thisRecall_Loop[paramName]
        
        # --- Prepare to start Routine "recall_loop" ---
        # create an object to store info about Routine recall_loop
        recall_loop = data.Routine(
            name='recall_loop',
            components=[],
        )
        recall_loop.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code_4
        current_recall = face_color_pairs[recall_loop.thisN]
        # store start times for recall_loop
        recall_loop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        recall_loop.tStart = globalClock.getTime(format='float')
        recall_loop.status = STARTED
        thisExp.addData('recall_loop.started', recall_loop.tStart)
        recall_loop.maxDuration = None
        # keep track of which components have finished
        recall_loopComponents = recall_loop.components
        for thisComponent in recall_loop.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "recall_loop" ---
        thisExp.currentRoutine = recall_loop
        recall_loop.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisRecall_Loop, 'status') and thisRecall_Loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=recall_loop,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                recall_loop.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if recall_loop.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in recall_loop.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "recall_loop" ---
        for thisComponent in recall_loop.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for recall_loop
        recall_loop.tStop = globalClock.getTime(format='float')
        recall_loop.tStopRefresh = tThisFlipGlobal
        thisExp.addData('recall_loop.stopped', recall_loop.tStop)
        # the Routine "recall_loop" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "Recall_Trial" ---
        # create an object to store info about Routine Recall_Trial
        Recall_Trial = data.Routine(
            name='Recall_Trial',
            components=[recall_face, Recall_prompt, recall_key],
        )
        Recall_Trial.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        recall_face.setImage(current_recall['face_image'])
        # create starting attributes for recall_key
        recall_key.keys = []
        recall_key.rt = []
        _recall_key_allKeys = []
        # store start times for Recall_Trial
        Recall_Trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        Recall_Trial.tStart = globalClock.getTime(format='float')
        Recall_Trial.status = STARTED
        thisExp.addData('Recall_Trial.started', Recall_Trial.tStart)
        Recall_Trial.maxDuration = None
        # keep track of which components have finished
        Recall_TrialComponents = Recall_Trial.components
        for thisComponent in Recall_Trial.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "Recall_Trial" ---
        thisExp.currentRoutine = Recall_Trial
        Recall_Trial.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisRecall_Loop, 'status') and thisRecall_Loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *recall_face* updates
            
            # if recall_face is starting this frame...
            if recall_face.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                recall_face.frameNStart = frameN  # exact frame index
                recall_face.tStart = t  # local t and not account for scr refresh
                recall_face.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(recall_face, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'recall_face.started')
                # update status
                recall_face.status = STARTED
                recall_face.setAutoDraw(True)
            
            # if recall_face is active this frame...
            if recall_face.status == STARTED:
                # update params
                pass
            
            # if recall_face is stopping this frame...
            if recall_face.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > recall_face.tStartRefresh + 10-frameTolerance:
                    # keep track of stop time/frame for later
                    recall_face.tStop = t  # not accounting for scr refresh
                    recall_face.tStopRefresh = tThisFlipGlobal  # on global time
                    recall_face.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'recall_face.stopped')
                    # update status
                    recall_face.status = FINISHED
                    recall_face.setAutoDraw(False)
            
            # *Recall_prompt* updates
            
            # if Recall_prompt is starting this frame...
            if Recall_prompt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                Recall_prompt.frameNStart = frameN  # exact frame index
                Recall_prompt.tStart = t  # local t and not account for scr refresh
                Recall_prompt.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(Recall_prompt, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'Recall_prompt.started')
                # update status
                Recall_prompt.status = STARTED
                Recall_prompt.setAutoDraw(True)
            
            # if Recall_prompt is active this frame...
            if Recall_prompt.status == STARTED:
                # update params
                pass
            
            # if Recall_prompt is stopping this frame...
            if Recall_prompt.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > Recall_prompt.tStartRefresh + 10-frameTolerance:
                    # keep track of stop time/frame for later
                    Recall_prompt.tStop = t  # not accounting for scr refresh
                    Recall_prompt.tStopRefresh = tThisFlipGlobal  # on global time
                    Recall_prompt.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'Recall_prompt.stopped')
                    # update status
                    Recall_prompt.status = FINISHED
                    Recall_prompt.setAutoDraw(False)
            
            # *recall_key* updates
            waitOnFlip = False
            
            # if recall_key is starting this frame...
            if recall_key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                recall_key.frameNStart = frameN  # exact frame index
                recall_key.tStart = t  # local t and not account for scr refresh
                recall_key.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(recall_key, 'tStartRefresh')  # time at next scr refresh
                # update status
                recall_key.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(recall_key.clock.reset)  # t=0 on next screen flip
            if recall_key.status == STARTED and not waitOnFlip:
                theseKeys = recall_key.getKeys(keyList=['r','b','g','y'], ignoreKeys=["escape"], waitRelease=False)
                _recall_key_allKeys.extend(theseKeys)
                if len(_recall_key_allKeys):
                    recall_key.keys = _recall_key_allKeys[0].name  # just the first key pressed
                    recall_key.rt = _recall_key_allKeys[0].rt
                    recall_key.duration = _recall_key_allKeys[0].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=Recall_Trial,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                Recall_Trial.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if Recall_Trial.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in Recall_Trial.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "Recall_Trial" ---
        for thisComponent in Recall_Trial.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for Recall_Trial
        Recall_Trial.tStop = globalClock.getTime(format='float')
        Recall_Trial.tStopRefresh = tThisFlipGlobal
        thisExp.addData('Recall_Trial.stopped', Recall_Trial.tStop)
        # check responses
        if recall_key.keys in ['', [], None]:  # No response was made
            recall_key.keys = None
        Recall_Loop.addData('recall_key.keys',recall_key.keys)
        if recall_key.keys != None:  # we had a response
            Recall_Loop.addData('recall_key.rt', recall_key.rt)
            Recall_Loop.addData('recall_key.duration', recall_key.duration)
        # Run 'End Routine' code from recall_code
        response_color = key_to_color.get(recall_key.keys[0], 'none') if recall_key.keys else 'none'
        recall_correct = (response_color == current_recall['ink_color'])
        
        # Store temporarily
        _last_recall_correct = recall_correct
        _last_response_color = response_color
        # the Routine "Recall_Trial" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "Confidence_Rating" ---
        # create an object to store info about Routine Confidence_Rating
        Confidence_Rating = data.Routine(
            name='Confidence_Rating',
            components=[conf_scale, conf_key, text_2],
        )
        Confidence_Rating.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # create starting attributes for conf_key
        conf_key.keys = []
        conf_key.rt = []
        _conf_key_allKeys = []
        # store start times for Confidence_Rating
        Confidence_Rating.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        Confidence_Rating.tStart = globalClock.getTime(format='float')
        Confidence_Rating.status = STARTED
        thisExp.addData('Confidence_Rating.started', Confidence_Rating.tStart)
        Confidence_Rating.maxDuration = None
        # keep track of which components have finished
        Confidence_RatingComponents = Confidence_Rating.components
        for thisComponent in Confidence_Rating.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "Confidence_Rating" ---
        thisExp.currentRoutine = Confidence_Rating
        Confidence_Rating.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisRecall_Loop, 'status') and thisRecall_Loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *conf_scale* updates
            
            # if conf_scale is starting this frame...
            if conf_scale.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                conf_scale.frameNStart = frameN  # exact frame index
                conf_scale.tStart = t  # local t and not account for scr refresh
                conf_scale.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(conf_scale, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'conf_scale.started')
                # update status
                conf_scale.status = STARTED
                conf_scale.setAutoDraw(True)
            
            # if conf_scale is active this frame...
            if conf_scale.status == STARTED:
                # update params
                pass
            
            # *conf_key* updates
            waitOnFlip = False
            
            # if conf_key is starting this frame...
            if conf_key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                conf_key.frameNStart = frameN  # exact frame index
                conf_key.tStart = t  # local t and not account for scr refresh
                conf_key.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(conf_key, 'tStartRefresh')  # time at next scr refresh
                # update status
                conf_key.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(conf_key.clock.reset)  # t=0 on next screen flip
            if conf_key.status == STARTED and not waitOnFlip:
                theseKeys = conf_key.getKeys(keyList=['1','2','3','4','5','6','7'], ignoreKeys=["escape"], waitRelease=False)
                _conf_key_allKeys.extend(theseKeys)
                if len(_conf_key_allKeys):
                    conf_key.keys = _conf_key_allKeys[0].name  # just the first key pressed
                    conf_key.rt = _conf_key_allKeys[0].rt
                    conf_key.duration = _conf_key_allKeys[0].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # *text_2* updates
            
            # if text_2 is starting this frame...
            if text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_2.frameNStart = frameN  # exact frame index
                text_2.tStart = t  # local t and not account for scr refresh
                text_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_2.started')
                # update status
                text_2.status = STARTED
                text_2.setAutoDraw(True)
            
            # if text_2 is active this frame...
            if text_2.status == STARTED:
                # update params
                pass
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=Confidence_Rating,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                Confidence_Rating.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if Confidence_Rating.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in Confidence_Rating.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "Confidence_Rating" ---
        for thisComponent in Confidence_Rating.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for Confidence_Rating
        Confidence_Rating.tStop = globalClock.getTime(format='float')
        Confidence_Rating.tStopRefresh = tThisFlipGlobal
        thisExp.addData('Confidence_Rating.stopped', Confidence_Rating.tStop)
        # check responses
        if conf_key.keys in ['', [], None]:  # No response was made
            conf_key.keys = None
        Recall_Loop.addData('conf_key.keys',conf_key.keys)
        if conf_key.keys != None:  # we had a response
            Recall_Loop.addData('conf_key.rt', conf_key.rt)
            Recall_Loop.addData('conf_key.duration', conf_key.duration)
        # Run 'End Routine' code from conf_code
        confidence = int(conf_key.keys[0]) if conf_key.keys else 0
        
        recall_data.append({
            'correct': _last_recall_correct,
            'confidence': confidence
        })
        
        thisExp.addData('recall_face', current_recall['face_image'])
        thisExp.addData('recall_correct_color', current_recall['ink_color'])
        thisExp.addData('recall_word', current_recall['word'])
        thisExp.addData('recall_response_color', _last_response_color)
        thisExp.addData('recall_correct', _last_recall_correct)
        thisExp.addData('recall_confidence', confidence)
        # the Routine "Confidence_Rating" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisRecall_Loop as finished
        if hasattr(thisRecall_Loop, 'status'):
            thisRecall_Loop.status = FINISHED
        # if awaiting a pause, pause now
        if Recall_Loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            Recall_Loop.status = STARTED
        thisExp.nextEntry()
        
    # completed 6.0 repeats of 'Recall_Loop'
    Recall_Loop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "Final_Feedback" ---
    # create an object to store info about Routine Final_Feedback
    Final_Feedback = data.Routine(
        name='Final_Feedback',
        components=[final_text, final_key],
    )
    Final_Feedback.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for final_key
    final_key.keys = []
    final_key.rt = []
    _final_key_allKeys = []
    # Run 'Begin Routine' code from final_code
    overall_accuracy = (total_correct / total_trials * 100) if total_trials > 0 else 0
    total_recall = len(recall_data)
    correct_recall = sum([1 for item in recall_data if item['correct']])
    recall_accuracy = (correct_recall / total_recall * 100) if total_recall > 0 else 0
    average_confidence = sum([item['confidence'] for item in recall_data]) / total_recall if total_recall > 0 else 0
    
    final_msg = f"""EXPERIMENT COMPLETE!
    
    === STROOP TASK PERFORMANCE ===
    Overall Accuracy: {total_correct}/{total_trials} ({overall_accuracy:.1f}%)
    Final Score: {total_score} points
    
    === MEMORY TEST PERFORMANCE ===
    Recall Accuracy: {correct_recall}/{total_recall} ({recall_accuracy:.1f}%)
    Average Confidence: {average_confidence:.2f} / 7
    
    Thank you for participating!
    
    Press SPACE to exit."""
    
    final_text.text = final_msg
    # store start times for Final_Feedback
    Final_Feedback.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Final_Feedback.tStart = globalClock.getTime(format='float')
    Final_Feedback.status = STARTED
    thisExp.addData('Final_Feedback.started', Final_Feedback.tStart)
    Final_Feedback.maxDuration = None
    # keep track of which components have finished
    Final_FeedbackComponents = Final_Feedback.components
    for thisComponent in Final_Feedback.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Final_Feedback" ---
    thisExp.currentRoutine = Final_Feedback
    Final_Feedback.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *final_text* updates
        
        # if final_text is starting this frame...
        if final_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            final_text.frameNStart = frameN  # exact frame index
            final_text.tStart = t  # local t and not account for scr refresh
            final_text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(final_text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'final_text.started')
            # update status
            final_text.status = STARTED
            final_text.setAutoDraw(True)
        
        # if final_text is active this frame...
        if final_text.status == STARTED:
            # update params
            pass
        
        # *final_key* updates
        waitOnFlip = False
        
        # if final_key is starting this frame...
        if final_key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            final_key.frameNStart = frameN  # exact frame index
            final_key.tStart = t  # local t and not account for scr refresh
            final_key.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(final_key, 'tStartRefresh')  # time at next scr refresh
            # update status
            final_key.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(final_key.clock.reset)  # t=0 on next screen flip
        if final_key.status == STARTED and not waitOnFlip:
            theseKeys = final_key.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _final_key_allKeys.extend(theseKeys)
            if len(_final_key_allKeys):
                final_key.keys = _final_key_allKeys[0].name  # just the first key pressed
                final_key.rt = _final_key_allKeys[0].rt
                final_key.duration = _final_key_allKeys[0].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Final_Feedback,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            Final_Feedback.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if Final_Feedback.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in Final_Feedback.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Final_Feedback" ---
    for thisComponent in Final_Feedback.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Final_Feedback
    Final_Feedback.tStop = globalClock.getTime(format='float')
    Final_Feedback.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Final_Feedback.stopped', Final_Feedback.tStop)
    # check responses
    if final_key.keys in ['', [], None]:  # No response was made
        final_key.keys = None
    thisExp.addData('final_key.keys',final_key.keys)
    if final_key.keys != None:  # we had a response
        thisExp.addData('final_key.rt', final_key.rt)
        thisExp.addData('final_key.duration', final_key.duration)
    thisExp.nextEntry()
    # the Routine "Final_Feedback" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
