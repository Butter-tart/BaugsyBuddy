/**
 * PixelPet Web App - Interactive Pet Care Interface
 */

const API_URL = 'http://localhost:5000';
const UPDATE_INTERVAL = 1000; // 1 second
const MOOD_EMOJIS = {
    'happy': '😄',
    'content': '😊',
    'neutral': '😐',
    'grumpy': '😠',
    'sad': '😢'
};

const ANIMATION_SPRITES = {
    'idle': '🐱',
    'bouncing': '🐾',
    'eating': '😋',
    'sleeping': '😴',
    'annoyed': '😾',
    'sad': '😿',
    'happy': '😻'
};

let petState = null;
let lastUpdateTime = 0;
let debugMode = false;

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    console.log('PixelPet initialized');
    
    // Set up event listeners
    document.getElementById('feed-btn').addEventListener('click', feedPet);
    document.getElementById('pet-btn').addEventListener('click', petPet);
    document.getElementById('play-btn').addEventListener('click', playWithPet);
    document.getElementById('sleep-btn').addEventListener('click', sleepPet);
    document.getElementById('reset-btn').addEventListener('click', resetPet);
    document.getElementById('refresh-btn').addEventListener('click', refreshState);

    // Start update loop
    updatePetState();
    setInterval(updatePetState, UPDATE_INTERVAL);

    // Update time display
    updateTimeDisplay();
    setInterval(updateTimeDisplay, 1000);

    // Enable debug mode with Ctrl+Shift+D
    document.addEventListener('keydown', (e) => {
        if (e.ctrlKey && e.shiftKey && e.key === 'D') {
            toggleDebugMode();
        }
    });
});

/**
 * Fetch pet state from API
 */
async function updatePetState() {
    try {
        const response = await fetch(`${API_URL}/api/pet`);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        
        petState = await response.json();
        lastUpdateTime = Date.now();
        
        // Update UI
        updateMoodDisplay();
        updateStatsDisplay();
        updateAnimationDisplay();
        updateInteractionTime();
        
        if (debugMode) {
            updateDebugInfo();
        }
    } catch (error) {
        console.error('Failed to fetch pet state:', error);
        showError('Cannot connect to pet server');
    }
}

/**
 * Update mood indicator
 */
function updateMoodDisplay() {
    if (!petState) return;

    const mood = petState.mood || 'neutral';
    document.getElementById('mood-emoji').textContent = MOOD_EMOJIS[mood] || '❓';
    document.getElementById('mood-text').textContent = mood.toUpperCase();
}

/**
 * Update stats bars
 */
function updateStatsDisplay() {
    if (!petState || !petState.stats) return;

    const stats = petState.stats;

    // Clamp values to 0-100
    const hunger = Math.max(0, Math.min(100, stats.hunger || 0));
    const energy = Math.max(0, Math.min(100, stats.energy || 0));
    const happiness = Math.max(0, Math.min(100, stats.happiness || 0));

    document.getElementById('hunger-bar').style.width = hunger + '%';
    document.getElementById('hunger-value').textContent = Math.round(hunger);

    document.getElementById('energy-bar').style.width = energy + '%';
    document.getElementById('energy-value').textContent = Math.round(energy);

    document.getElementById('happiness-bar').style.width = happiness + '%';
    document.getElementById('happiness-value').textContent = Math.round(happiness);

    // Update pet stats
    document.getElementById('stat-total-pets').textContent = stats.total_pets || 0;
    document.getElementById('stat-playtime').textContent = formatSeconds(stats.total_playtime || 0);

    if (stats.created_at) {
        const created = new Date(stats.created_at * 1000);
        document.getElementById('stat-created').textContent = created.toLocaleDateString();
    }
}

/**
 * Update animation display (sprite)
 */
function updateAnimationDisplay() {
    if (!petState) return;

    const animation = petState.animation || 'idle';
    const sprite = ANIMATION_SPRITES[animation] || '🐱';
    document.getElementById('pet-animation').textContent = sprite;
}

/**
 * Update "last interaction" timer
 */
function updateInteractionTime() {
    if (!petState) return;

    const minutes = petState.last_interaction_minutes || 0;
    let timeText = '';

    if (minutes < 1) {
        timeText = 'Just now';
    } else if (minutes < 2) {
        timeText = '1 minute ago';
    } else if (minutes < 60) {
        timeText = `${Math.floor(minutes)} minutes ago`;
    } else {
        const hours = Math.floor(minutes / 60);
        timeText = hours === 1 ? '1 hour ago' : `${hours} hours ago`;
    }

    document.getElementById('interaction-time').textContent = `Last pet: ${timeText}`;
}

/**
 * Update time display on the simulated display
 */
function updateTimeDisplay() {
    const now = new Date();
    const timeStr = now.toLocaleTimeString('en-US', { hour12: false });
    document.getElementById('pet-time').textContent = timeStr;
}

/**
 * API Call: Feed the pet
 */
async function feedPet() {
    await callAction('feed', '🍖 Feeding...');
}

/**
 * API Call: Pet the pet
 */
async function petPet() {
    await callAction('pet', '🤚 Petting...');
}

/**
 * API Call: Play with the pet
 */
async function playWithPet() {
    await callAction('play', '🎮 Playing...');
}

/**
 * API Call: Sleep
 */
async function sleepPet() {
    await callAction('sleep', '😴 Sleeping...');
}

/**
 * Generic action call helper
 */
async function callAction(action, loadingText) {
    const btn = document.getElementById(`${action}-btn`);
    btn.disabled = true;
    btn.textContent = loadingText;

    try {
        const response = await fetch(`${API_URL}/api/pet/${action}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });

        if (!response.ok) throw new Error(`HTTP ${response.status}`);

        const data = await response.json();
        
        // Show feedback message
        showMessage(data.message || `${action.toUpperCase()} action complete!`);
        
        // Update state
        await updatePetState();

    } catch (error) {
        console.error(`${action} failed:`, error);
        showError(`Failed to ${action} pet`);
    } finally {
        // Reset button
        setTimeout(() => {
            btn.disabled = false;
            btn.textContent = getButtonText(action);
        }, 500);
    }
}

/**
 * API Call: Reset pet
 */
async function resetPet() {
    if (!confirm('Are you sure you want to reset your pet?')) return;

    try {
        const response = await fetch(`${API_URL}/api/pet/reset`, { method: 'POST' });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);

        showMessage('Pet reset! 🌟');
        await updatePetState();
    } catch (error) {
        console.error('Reset failed:', error);
        showError('Failed to reset pet');
    }
}

/**
 * Manual refresh
 */
async function refreshState() {
    await updatePetState();
    showMessage('State refreshed! ♻️');
}

/**
 * Get original button text
 */
function getButtonText(action) {
    const texts = {
        'feed': '🍖 Feed',
        'pet': '🤚 Pet',
        'play': '🎮 Play',
        'sleep': '😴 Sleep'
    };
    return texts[action] || action;
}

/**
 * Show temporary feedback message
 */
function showMessage(text) {
    const messageEl = document.getElementById('feedback-message');
    messageEl.textContent = text;
    messageEl.style.color = 'var(--primary)';
    
    setTimeout(() => {
        messageEl.textContent = '';
    }, 2000);
}

/**
 * Show error message
 */
function showError(text) {
    const messageEl = document.getElementById('feedback-message');
    messageEl.textContent = `❌ ${text}`;
    messageEl.style.color = '#FF6B6B';
    
    setTimeout(() => {
        messageEl.textContent = '';
    }, 3000);
}

/**
 * Format seconds to readable time
 */
function formatSeconds(seconds) {
    if (seconds < 60) return `${seconds}s`;
    if (seconds < 3600) return `${Math.floor(seconds / 60)}m`;
    return `${Math.floor(seconds / 3600)}h`;
}

/**
 * Toggle debug mode
 */
function toggleDebugMode() {
    debugMode = !debugMode;
    const debugSection = document.querySelector('.debug');
    debugSection.style.display = debugMode ? 'block' : 'none';
    console.log(`Debug mode: ${debugMode ? 'ON' : 'OFF'}`);
}

/**
 * Update debug info panel
 */
function updateDebugInfo() {
    if (!petState) return;

    const info = {
        'API URL': API_URL,
        'Last Update': new Date(lastUpdateTime).toLocaleTimeString(),
        'Mood': petState.mood,
        'Animation': petState.animation,
        'Hunger': petState.stats?.hunger.toFixed(1),
        'Energy': petState.stats?.energy.toFixed(1),
        'Happiness': petState.stats?.happiness.toFixed(1),
        'Last Interaction (min)': petState.last_interaction_minutes?.toFixed(1),
        'Server Time': new Date(petState.timestamp * 1000).toLocaleTimeString()
    };

    const debugInfo = document.getElementById('debug-info');
    debugInfo.innerHTML = '<pre>' + JSON.stringify(info, null, 2) + '</pre>';
}
