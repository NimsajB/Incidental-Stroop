// ============================================================================
// FACE-BUILDING STROOP TASK - PSITURK VERSION
// JavaScript implementation for web-based deployment
// ============================================================================

// Global variables
let psiturk;
let taskData = [];
let participantInfo = {};
let taskState = {
    currentBlock: 0,
    currentTrial: 0,
    blockScore: 0,
    totalScore: 0,
    totalCorrect: 0,
    totalTrials: 0,
    fastForwardMode: false
};

// Task configuration
const STIMULUS_DURATION = 2000;  // 2 seconds in milliseconds
const RT_DEADLINE = 750;  // 750ms for reward
const NUM_BLOCKS = 10;
const TRIALS_PER_BLOCK = 8;
const TOTAL_TRIALS = NUM_BLOCKS * TRIALS_PER_BLOCK;

// Stimulus paths (relative to static folder)
const STIMULUS_PATHS = {
    faces: 'images/faces/',
    buildings: 'images/buildings/'
};

// Conditions
const CONDITIONS = [
    {
        name: 'High Reward',
        type: 'reward',
        baseCorrectPoints: 1.00,
        incorrectPoints: -0.10,
        cueText: '🎁 HIGH REWARD BLOCK 🎁<br><br>' +
                 'Fast & Correct: +$1.00<br>' +
                 'Incorrect: -$0.10<br><br>' +
                 'Respond as quickly and accurately as possible!<br><br>' +
                 'Press SPACE when ready',
        cueColor: '#1B998B'
    },
    {
        name: 'High Penalty',
        type: 'penalty',
        baseCorrectPoints: 0.10,
        incorrectPoints: -1.00,
        cueText: '⚠️ HIGH PENALTY BLOCK ⚠️<br><br>' +
                 'Fast & Correct: +$0.10<br>' +
                 'Incorrect: -$1.00<br><br>' +
                 'Respond as quickly and accurately as possible!<br><br>' +
                 'Press SPACE when ready',
        cueColor: '#D62828'
    }
];

// ============================================================================
// INITIALIZATION
// ============================================================================

window.onload = function() {
    // Initialize PsiTurk
    psiturk = new PsiTurk(uniqueId, adServerLoc, mode);
    
    // Get counterbalancing info
    initializeParticipant();
    
    // Start task
    startTask();
};

function initializeParticipant() {
    // Randomly assign key mapping (counterbalancing)
    const randomAssignment = Math.random() > 0.5;
    
    if (randomAssignment) {
        participantInfo.faceKey = 'f';
        participantInfo.buildingKey = 'j';
        participantInfo.keyAssignment = "F = FACE, J = BUILDING";
        participantInfo.counterbalanceCondition = 'A';
    } else {
        participantInfo.faceKey = 'j';
        participantInfo.buildingKey = 'f';
        participantInfo.keyAssignment = "F = BUILDING, J = FACE";
        participantInfo.counterbalanceCondition = 'B';
    }
    
    console.log('Participant counterbalancing:', participantInfo.keyAssignment);
}

// ============================================================================
// MAIN TASK FLOW
// ============================================================================

function startTask() {
    showInstructions();
}

function showInstructions() {
    const instructionsHTML = `
        <div class="instruction-screen">
            <h1>FACE-BUILDING CATEGORIZATION TASK</h1>
            <p>You will see images of FACES or BUILDINGS with words overlaid.</p>
            <p><strong>Your task:</strong> Categorize the IMAGE (ignore the word)</p>
            <p class="key-assignment">${participantInfo.keyAssignment}</p>
            <p>Respond as <strong>QUICKLY</strong> and <strong>ACCURATELY</strong> as possible.</p>
            <hr style="margin: 30px 0;">
            <p><strong>PRACTICE:</strong></p>
            <p>First, you will learn the key mapping (5 correct in a row).</p>
            <p>Then, you will practice with words overlaid (5 correct in a row).</p>
            <hr style="margin: 30px 0;">
            <p><em>Press SPACE to begin practice</em></p>
        </div>
    `;
    
    displayContent(instructionsHTML);
    
    document.addEventListener('keydown', function handler(e) {
        if (e.code === 'Space') {
            e.preventDefault();
            document.removeEventListener('keydown', handler);
            startMappingPractice();
        }
    });
}

function startMappingPractice() {
    console.log('Starting mapping practice...');
    
    const practiceState = {
        consecutiveCorrect: 0,
        trialNum: 0,
        trials: generatePracticeMappingTrials()
    };
    
    runMappingPracticeTrial(practiceState);
}

function generatePracticeMappingTrials() {
    // Generate random face/building trials without words
    const trials = [];
    
    for (let i = 0; i < 100; i++) {
        if (i % 2 === 0) {
            // Face trial
            trials.push({
                imageType: 'face',
                correctResponse: participantInfo.faceKey
            });
        } else {
            // Building trial
            trials.push({
                imageType: 'building',
                correctResponse: participantInfo.buildingKey
            });
        }
    }
    
    return trials;
}

function runMappingPracticeTrial(practiceState) {
    if (practiceState.consecutiveCorrect >= 5) {
        // Mapping practice complete
        showMappingPracticeComplete();
        return;
    }
    
    const trial = practiceState.trials[practiceState.trialNum % practiceState.trials.length];
    practiceState.trialNum++;
    
    // Show fixation
    displayContent('<div class="fixation">+</div>');
    
    setTimeout(() => {
        // Show stimulus (image only, no word)
        const stimulusHTML = `
            <div class="stimulus-container">
                <img src="${generateImagePath(trial.imageType)}" class="stimulus-image" id="stimulus-image">
            </div>
        `;
        
        displayContent(stimulusHTML);
        
        const trialStart = performance.now();
        let responded = false;
        
        const trialHandler = (e) => {
            if (responded) return;
            
            const responseKey = e.key.toLowerCase();
            
            if (responseKey === participantInfo.faceKey || responseKey === participantInfo.buildingKey) {
                responded = true;
                document.removeEventListener('keydown', trialHandler);
                
                const rt = (performance.now() - trialStart) / 1000;
                const correct = responseKey === trial.correctResponse;
                
                // Show feedback
                const feedbackClass = correct ? 'feedback-correct' : 'feedback-incorrect';
                const feedbackText = correct ? 
                    `Correct! (${practiceState.consecutiveCorrect + 1}/5)` : 
                    'Incorrect - Try again!';
                
                displayContent(`<div class="feedback-message ${feedbackClass}">${feedbackText}</div>`);
                
                // Update consecutive correct
                if (correct) {
                    practiceState.consecutiveCorrect++;
                } else {
                    practiceState.consecutiveCorrect = 0;
                }
                
                setTimeout(() => {
                    runMappingPracticeTrial(practiceState);
                }, 1000);
            }
        };
        
        document.addEventListener('keydown', trialHandler);
        
        // Auto-advance after 2 seconds if no response
        setTimeout(() => {
            if (!responded) {
                document.removeEventListener('keydown', trialHandler);
                displayContent(`<div class="feedback-message feedback-incorrect">No response - Time's up!</div>`);
                practiceState.consecutiveCorrect = 0;
                
                setTimeout(() => {
                    runMappingPracticeTrial(practiceState);
                }, 1000);
            }
        }, STIMULUS_DURATION);
        
    }, 500);
}

function showMappingPracticeComplete() {
    const continueHTML = `
        <div class="instruction-screen">
            <h1>KEY MAPPING LEARNED!</h1>
            <p>Now you will practice with WORDS overlaid on the images.</p>
            <p><strong>Remember:</strong> Categorize the IMAGE, ignore the WORD.</p>
            <p>Practice continues until you get 5 correct in a row.</p>
            <p style="margin-top: 40px;"><em>Press SPACE to continue</em></p>
        </div>
    `;
    
    displayContent(continueHTML);
    
    document.addEventListener('keydown', function handler(e) {
        if (e.code === 'Space') {
            e.preventDefault();
            document.removeEventListener('keydown', handler);
            startStroopPractice();
        }
    });
}

function startStroopPractice() {
    console.log('Starting Stroop practice...');
    
    const practiceState = {
        consecutiveCorrect: 0,
        trialNum: 0,
        trials: generateStroopPracticeTrials()
    };
    
    runStroopPracticeTrial(practiceState);
}

function generateStroopPracticeTrials() {
    // Generate face/building trials with congruent/incongruent words
    const trials = [];
    
    for (let i = 0; i < 100; i++) {
        if (i % 2 === 0) {
            // Face trial
            const word = (i % 4 === 0) ? 'FACE' : 'BUILDING';
            const congruency = (i % 4 === 0) ? 'congruent' : 'incongruent';
            
            trials.push({
                imageType: 'face',
                word: word,
                congruency: congruency,
                correctResponse: participantInfo.faceKey
            });
        } else {
            // Building trial
            const word = (i % 4 === 1) ? 'BUILDING' : 'FACE';
            const congruency = (i % 4 === 1) ? 'congruent' : 'incongruent';
            
            trials.push({
                imageType: 'building',
                word: word,
                congruency: congruency,
                correctResponse: participantInfo.buildingKey
            });
        }
    }
    
    // Shuffle
    return trials.sort(() => Math.random() - 0.5);
}

function runStroopPracticeTrial(practiceState) {
    if (practiceState.consecutiveCorrect >= 5) {
        // Stroop practice complete - start main task
        showPracticeComplete();
        return;
    }
    
    const trial = practiceState.trials[practiceState.trialNum % practiceState.trials.length];
    practiceState.trialNum++;
    
    // Show fixation
    displayContent('<div class="fixation">+</div>');
    
    setTimeout(() => {
        // Show stimulus with word
        const stimulusHTML = `
            <div class="stimulus-container">
                <img src="${generateImagePath(trial.imageType)}" class="stimulus-image" id="stimulus-image">
                <div class="stimulus-word">${trial.word}</div>
            </div>
        `;
        
        displayContent(stimulusHTML);
        
        const trialStart = performance.now();
        let responded = false;
        
        const trialHandler = (e) => {
            if (responded) return;
            
            const responseKey = e.key.toLowerCase();
            
            if (responseKey === participantInfo.faceKey || responseKey === participantInfo.buildingKey) {
                responded = true;
                document.removeEventListener('keydown', trialHandler);
                
                // Remove word on response
                const wordElement = document.querySelector('.stimulus-word');
                if (wordElement) wordElement.style.display = 'none';
                
                const rt = (performance.now() - trialStart) / 1000;
                const correct = responseKey === trial.correctResponse;
                
                // Show feedback
                const feedbackClass = correct ? 'feedback-correct' : 'feedback-incorrect';
                const feedbackText = correct ? 
                    `Correct! (${practiceState.consecutiveCorrect + 1}/5)` : 
                    'Incorrect - Try again!';
                
                displayContent(`<div class="feedback-message ${feedbackClass}">${feedbackText}</div>`);
                
                // Update consecutive correct
                if (correct) {
                    practiceState.consecutiveCorrect++;
                } else {
                    practiceState.consecutiveCorrect = 0;
                }
                
                setTimeout(() => {
                    runStroopPracticeTrial(practiceState);
                }, 1000);
            }
        };
        
        document.addEventListener('keydown', trialHandler);
        
        // Auto-advance after 2 seconds if no response
        setTimeout(() => {
            if (!responded) {
                document.removeEventListener('keydown', trialHandler);
                displayContent(`<div class="feedback-message feedback-incorrect">No response - Time's up!</div>`);
                practiceState.consecutiveCorrect = 0;
                
                setTimeout(() => {
                    runStroopPracticeTrial(practiceState);
                }, 1000);
            }
        }, STIMULUS_DURATION);
        
    }, 500);
}

function showPracticeComplete() {
    const continueHTML = `
        <div class="instruction-screen">
            <h1>PRACTICE COMPLETE!</h1>
            <p>Now you will begin the main task with points.</p>
            <p><strong>Remember:</strong> Respond quickly for bonus points!</p>
            <p style="margin-top: 40px;"><em>Press SPACE to begin the main task</em></p>
        </div>
    `;
    
    displayContent(continueHTML);
    
    document.addEventListener('keydown', function handler(e) {
        if (e.code === 'Space') {
            e.preventDefault();
            document.removeEventListener('keydown', handler);
            generateAndStartMainTask();
        }
    });
}

function generateAndStartMainTask() {
    // Generate all blocks (5 reward + 5 penalty, randomly ordered)
    const allBlocks = generateMainTaskBlocks();
    taskState.blocks = allBlocks;
    
    runMainTask();
}

function generateMainTaskBlocks() {
    const blocks = [];
    let faceIdx = 0;
    let buildingIdx = 0;
    
    // Would load actual images here - for now, placeholder
    // Create 5 reward blocks
    for (let b = 0; b < 5; b++) {
        const condition = CONDITIONS[0];  // Reward
        const trials = generateBlockTrials(condition, 8, faceIdx, buildingIdx);
        faceIdx += 4;
        buildingIdx += 4;
        blocks.push({
            condition: condition,
            trials: trials.sort(() => Math.random() - 0.5)
        });
    }
    
    // Create 5 penalty blocks
    for (let b = 0; b < 5; b++) {
        const condition = CONDITIONS[1];  // Penalty
        const trials = generateBlockTrials(condition, 8, faceIdx, buildingIdx);
        faceIdx += 4;
        buildingIdx += 4;
        blocks.push({
            condition: condition,
            trials: trials.sort(() => Math.random() - 0.5)
        });
    }
    
    // Shuffle block order
    return blocks.sort(() => Math.random() - 0.5);
}

function generateBlockTrials(condition, numTrials, faceIdx, buildingIdx) {
    const trials = [];
    
    // 2 face congruent, 2 building congruent, 2 face incongruent, 2 building incongruent
    trials.push({
        imageType: 'face',
        word: 'FACE',
        congruency: 'congruent',
        correctResponse: participantInfo.faceKey
    });
    trials.push({
        imageType: 'face',
        word: 'FACE',
        congruency: 'congruent',
        correctResponse: participantInfo.faceKey
    });
    trials.push({
        imageType: 'building',
        word: 'BUILDING',
        congruency: 'congruent',
        correctResponse: participantInfo.buildingKey
    });
    trials.push({
        imageType: 'building',
        word: 'BUILDING',
        congruency: 'congruent',
        correctResponse: participantInfo.buildingKey
    });
    trials.push({
        imageType: 'face',
        word: 'BUILDING',
        congruency: 'incongruent',
        correctResponse: participantInfo.faceKey
    });
    trials.push({
        imageType: 'face',
        word: 'BUILDING',
        congruency: 'incongruent',
        correctResponse: participantInfo.faceKey
    });
    trials.push({
        imageType: 'building',
        word: 'FACE',
        congruency: 'incongruent',
        correctResponse: participantInfo.buildingKey
    });
    trials.push({
        imageType: 'building',
        word: 'FACE',
        congruency: 'incongruent',
        correctResponse: participantInfo.buildingKey
    });
    
    return trials;
}

function runMainTask() {
    console.log('Starting main task with', taskState.blocks.length, 'blocks');
    runBlock(0);
}

function runBlock(blockNum) {
    if (blockNum >= taskState.blocks.length) {
        // Task complete
        showTaskComplete();
        return;
    }
    
    taskState.currentBlock = blockNum;
    taskState.blockScore = 0;
    
    const block = taskState.blocks[blockNum];
    showBlockCue(block, blockNum);
}

function showBlockCue(block, blockNum) {
    const cueHTML = `
        <div class="block-cue ${block.condition.type}">
            <h2>${block.condition.cueText}</h2>
        </div>
    `;
    
    displayContent(cueHTML);
    
    const cueStart = performance.now();
    const MIN_CUE_DURATION = 4000;  // 4 seconds minimum
    let spacePressed = false;
    
    const spaceHandler = (e) => {
        if (e.code === 'Space') {
            spacePressed = true;
            if (performance.now() - cueStart >= MIN_CUE_DURATION) {
                document.removeEventListener('keydown', spaceHandler);
                runBlockTrial(blockNum, 0);
            }
        }
    };
    
    document.addEventListener('keydown', spaceHandler);
    
    // Auto-advance after minimum time
    setTimeout(() => {
        if (!spacePressed) {
            document.removeEventListener('keydown', spaceHandler);
            runBlockTrial(blockNum, 0);
        }
    }, MIN_CUE_DURATION);
}

function runBlockTrial(blockNum, trialInBlock) {
    const block = taskState.blocks[blockNum];
    
    if (trialInBlock >= block.trials.length) {
        // Block complete - show feedback
        showBlockFeedback(blockNum);
        return;
    }
    
    const trial = block.trials[trialInBlock];
    
    // Show fixation
    displayContent('<div class="fixation">+</div>');
    updateScoreDisplay();
    
    setTimeout(() => {
        // Show stimulus
        const stimulusHTML = `
            <div class="stimulus-container">
                <img src="${generateImagePath(trial.imageType)}" class="stimulus-image" id="stimulus-image">
                <div class="stimulus-word">${trial.word}</div>
            </div>
        `;
        
        displayContent(stimulusHTML);
        updateScoreDisplay();
        
        const trialStart = performance.now();
        let responded = false;
        
        const responseHandler = (e) => {
            if (responded) return;
            
            const responseKey = e.key.toLowerCase();
            
            if (responseKey === participantInfo.faceKey || responseKey === participantInfo.buildingKey) {
                responded = true;
                document.removeEventListener('keydown', responseHandler);
                
                // Remove word on response (visual feedback)
                const wordElement = document.querySelector('.stimulus-word');
                if (wordElement) wordElement.style.display = 'none';
                
                const rt = (performance.now() - trialStart) / 1000;
                const correct = responseKey === trial.correctResponse;
                
                // Calculate points
                const points = calculatePoints(correct, rt, block.condition);
                
                // Update scores
                taskState.blockScore += points;
                taskState.totalScore += points;
                if (correct) taskState.totalCorrect++;
                taskState.totalTrials++;
                
                // Log trial data
                taskData.push({
                    blockNum: blockNum + 1,
                    trialInBlock: trialInBlock + 1,
                    incentiveType: block.condition.type,
                    imageType: trial.imageType,
                    word: trial.word,
                    congruency: trial.congruency,
                    correctResponse: trial.correctResponse,
                    responseKey: responseKey,
                    rt: rt,
                    correct: correct,
                    pointsChange: points,
                    blockScore: taskState.blockScore,
                    totalScore: taskState.totalScore
                });
                
                // Brief inter-trial interval
                setTimeout(() => {
                    runBlockTrial(blockNum, trialInBlock + 1);
                }, 200);
            }
        };
        
        document.addEventListener('keydown', responseHandler);
        
        // Auto-advance after stimulus duration (2 seconds)
        setTimeout(() => {
            if (!responded) {
                document.removeEventListener('keydown', responseHandler);
                
                // No response = timeout
                const rt = STIMULUS_DURATION / 1000;
                const correct = false;
                const points = calculatePoints(correct, rt, block.condition);
                
                taskState.blockScore += points;
                taskState.totalScore += points;
                taskState.totalTrials++;
                
                taskData.push({
                    blockNum: blockNum + 1,
                    trialInBlock: trialInBlock + 1,
                    incentiveType: block.condition.type,
                    imageType: trial.imageType,
                    word: trial.word,
                    congruency: trial.congruency,
                    correctResponse: trial.correctResponse,
                    responseKey: null,
                    rt: rt,
                    correct: false,
                    pointsChange: points,
                    blockScore: taskState.blockScore,
                    totalScore: taskState.totalScore
                });
                
                setTimeout(() => {
                    runBlockTrial(blockNum, trialInBlock + 1);
                }, 200);
            }
        }, STIMULUS_DURATION);
        
    }, 500);
}

function calculatePoints(correct, rt, condition) {
    if (correct && rt < (RT_DEADLINE / 1000)) {
        return condition.baseCorrectPoints;
    } else if (correct && rt >= (RT_DEADLINE / 1000)) {
        return 0;
    } else {
        return condition.incorrectPoints;
    }
}

function showBlockFeedback(blockNum) {
    const block = taskState.blocks[blockNum];
    const blockAccuracy = taskState.blocks[blockNum].trials.length > 0 ?
        (taskState.totalCorrect / (blockNum + 1) * 100) : 0;
    
    const feedbackHTML = `
        <div class="block-feedback">
            <h2>BLOCK ${blockNum + 1} of ${taskState.blocks.length} COMPLETE</h2>
            <p><strong>Block Type:</strong> ${block.condition.name}</p>
            <p><strong>Block Earnings:</strong> $${taskState.blockScore.toFixed(2)}</p>
            <p><strong>Total Earnings:</strong> $${taskState.totalScore.toFixed(2)}</p>
            <p class="continue-prompt"><em>Press SPACE to continue</em></p>
        </div>
    `;
    
    displayContent(feedbackHTML);
    
    document.addEventListener('keydown', function handler(e) {
        if (e.code === 'Space') {
            e.preventDefault();
            document.removeEventListener('keydown', handler);
            runBlock(blockNum + 1);
        }
    });
}

function showTaskComplete() {
    const completeHTML = `
        <div class="instruction-screen">
            <h1>TASK COMPLETE!</h1>
            <p><strong>Overall Accuracy:</strong> ${(taskState.totalCorrect / taskState.totalTrials * 100).toFixed(1)}%</p>
            <p><strong>Total Earnings:</strong> $${taskState.totalScore.toFixed(2)}</p>
            <p style="margin-top: 40px; font-size: 16px; color: #666;">
                <em>Thank you for participating!</em>
            </p>
        </div>
    `;
    
    displayContent(completeHTML);
    
    // Submit data to PsiTurk
    submitTaskData();
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

function displayContent(html) {
    document.getElementById('jspsych-target').innerHTML = html;
}

function updateScoreDisplay() {
    const scoreDisplay = document.querySelector('.score-display');
    if (scoreDisplay) {
        scoreDisplay.innerHTML = `Block Score: $${taskState.blockScore.toFixed(2)}`;
    }
}

function generateImagePath(imageType) {
    // Placeholder - in real implementation, load actual images
    if (imageType === 'face') {
        return STIMULUS_PATHS.faces + 'placeholder_face.jpg';
    } else {
        return STIMULUS_PATHS.buildings + 'placeholder_building.jpg';
    }
}

function submitTaskData() {
    // Prepare data for submission
    const dataToSubmit = {
        counterbalanceCondition: participantInfo.counterbalanceCondition,
        keyAssignment: participantInfo.keyAssignment,
        totalScore: taskState.totalScore,
        totalCorrect: taskState.totalCorrect,
        totalTrials: taskState.totalTrials,
        taskData: taskData
    };
    
    // Submit to PsiTurk
    psiturk.recordTrialData(dataToSubmit);
    psiturk.saveData();
    psiturk.completeHIT();
}