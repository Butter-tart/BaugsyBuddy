# PixelPet Development Guide

## Project Overview

PixelPet is a split-architecture application:

- **Backend**: Python Flask API (`app.py`) running on RPi or your PC
- **Display**: E-ink display controller (`display_controller.py`) on RPi  
- **Frontend**: Web dashboard (HTML/CSS/JS) accessible from any browser

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Your PC / Browser                       │
│                    (Web Dashboard @ :5000)                   │
└──────────────────────────────┬──────────────────────────────┘
                               │ HTTP REST API
                               │
                    ┌──────────▼──────────┐
                    │  Flask Backend API  │
                    │   (app.py)          │
                    │                     │
                    │ • Pet State Mgmt    │
                    │ • Mood Engine       │
                    │ • Persistence       │
                    └──────────┬──────────┘
                               │ Local Request
                    ┌──────────▼──────────┐
                    │ Display Controller  │
                    │ (display_controller) │
                    │                     │
                    │ • Rendering         │
                    │ • Animation Loop    │
                    │ • E-ink Driver      │
                    └──────────┬──────────┘
                               │ SPI
                    ┌──────────▼──────────┐
                    │  Waveshare Display  │
                    │  (2.13" e-ink)      │
                    └─────────────────────┘
```

## Development Setup

### Quick Start (Windows/Mac/Linux)

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/pixelpet.git
cd pixelpet

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run backend server
python3 app.py

# 5. Open browser
# http://localhost:5000
```

### On Raspberry Pi

```bash
# Same as above, but optionally with display controller:

# Terminal 1: Backend
python3 app.py

# Terminal 2: Display (if you have the hardware)
python3 display_controller.py
```

## Code Walkthrough

### 1. Pet State Engine (`pet_state.py`)

Manages all pet state and mood logic:

```python
class PetMoodEngine:
    - stats: hunger, energy, happiness, interaction timestamps
    - mood: calculated based on stats
    - Methods: feed(), pet(), play(), sleep(), update()
    - Persistence: get_state() returns JSON-serializable dict
```

**Key Logic:**
- Hunger increases every 5 minutes (10 points per update)
- Energy decreases during play, recovers during rest
- Happiness degrades if pet isn't petted frequently
- Mood is recalculated after each action/update

**Extending:**
Add new stats by editing the `PetStats` dataclass and updating `_calculate_mood()`

### 2. Flask API (`app.py`)

REST endpoints for pet interaction:

```
GET  /api/pet              → Current pet state
POST /api/pet/feed         → Feed action
POST /api/pet/pet          → Pet action
POST /api/pet/play         → Play action
POST /api/pet/sleep        → Sleep action
POST /api/pet/reset        → Reset pet (dev)
GET  /api/health           → Health check
```

**State Persistence:**
- Saves to `pet_state.json` after each action
- Loads from disk on startup
- Runs with CORS enabled for web dashboard

**Extending:**
Add new endpoints following the same pattern:
```python
@app.route('/api/pet/my-action', methods=['POST'])
def my_action():
    pet.my_method()
    save_pet_state()
    return jsonify({"state": pet.get_state()})
```

### 3. Sprite Animator (`sprite_animator.py`)

Frame-based animation system:

```python
class SpriteAnimator:
    - current_animation: AnimationType enum
    - frame_index: current frame number
    - SPRITES: dict of frame data for each animation
    - update(): increments frame based on elapsed time
    - get_current_frame(): returns ASCII sprite data
```

**Animation Format:**
Each sprite is a list of ASCII strings (frames):
```python
SPRITES = {
    AnimationType.BOUNCING: [
        ["  XX  ", " XXXX ", "...", ...],  # Frame 1
        ["  XX  ", " X  X ", "...", ...],  # Frame 2
        # ...
    ]
}
```

**Characters Used:**
- `X` = filled pixel
- `O` = circle/eye
- `-` = line/sleepy eye
- `^` = angry eyes
- Space = empty

**Extending:**
Add new animations to `SPRITES` dict and add corresponding `AnimationType` enum value.

### 4. Display Controller (`display_controller.py`)

Renders frames to e-ink display:

```python
class DisplayController:
    - fetch_pet_state(): GET from Flask API
    - render_frame(): PIL Image with pet + stats
    - display_frame(): Send to e-ink via SPI
    - run(): Main loop (can run async)
```

**Rendering Pipeline:**
1. Fetch pet state from API
2. Update animator frame
3. Render PIL Image:
   - Draw sprite (ASCII → pixels)
   - Draw stat bars
   - Draw mood indicator
   - Draw time
4. Send to display via SPI

**Extending:**
- Add new drawing methods: `_draw_something(draw)`
- Modify display resolution constants
- Adjust refresh rate and frame duration

### 5. Web Dashboard (`index.html`, `app.js`, `style.css`)

Frontend for controlling the pet:

**HTML Structure:**
- Pet display simulator (e-ink mockup)
- Status indicators
- Stat bars
- Action buttons
- Debug panel (Ctrl+Shift+D)

**JavaScript (`app.js`):**
- Polling loop: fetch pet state every 1 second
- Event handlers for action buttons
- UI update functions
- Error handling and messages

**Styling (`style.css`):**
- Retro 80s/90s pixel art aesthetic
- CRT scanlines (can enable)
- Responsive design
- CSS animations

**Extending:**
- Add new buttons and corresponding API calls
- Create new sections in HTML
- Add CSS animations and effects

## Common Development Tasks

### Add a New Pet Action

1. Add method to `PetMoodEngine` in `pet_state.py`:
```python
def dance(self):
    self.stats.happiness = min(100, self.stats.happiness + 10)
    self._calculate_mood()
    return "Boogie! 💃"
```

2. Add Flask endpoint in `app.py`:
```python
@app.route('/api/pet/dance', methods=['POST'])
def dance_pet():
    message = pet.dance()
    save_pet_state()
    return jsonify({
        "message": message,
        "state": pet.get_state(),
        "animation": "dancing"
    })
```

3. Add animation to `sprite_animator.py`:
```python
AnimationType.DANCING = "dancing"
SPRITES[AnimationType.DANCING] = [
    # Frame 1
    ["  XX  ", ...],
    # Frame 2
    ["  XX  ", ...],
]
```

4. Add button to `index.html`:
```html
<button id="dance-btn" class="action-btn dance">
    💃 Dance
</button>
```

5. Add handler to `app.js`:
```javascript
document.getElementById('dance-btn').addEventListener('click', async () => {
    await callAction('dance', '💃 Dancing...');
});
```

### Add New Mood Tier

1. Add to `Mood` enum in `pet_state.py`:
```python
class Mood(Enum):
    EUPHORIC = "euphoric"  # New!
    HAPPY = "happy"
    # ...
```

2. Update mood calculation logic
3. Update emoji map in `app.js`:
```javascript
const MOOD_EMOJIS = {
    'euphoric': '🎉',
    // ...
};
```

### Modify Display Resolution

1. Update constants in `display_controller.py`:
```python
DISPLAY_WIDTH = 300   # Was 250
DISPLAY_HEIGHT = 150  # Was 122
```

2. Update drawing functions accordingly

### Add Persistent Configuration

Create `config.py`:
```python
import json

CONFIG = {
    "animation_speed": 1.0,
    "display_refresh_rate": 2,
    "mood_calculation_interval": 10,
}

def load_config():
    try:
        with open('config.json') as f:
            return json.load(f)
    except:
        return CONFIG

def save_config(config):
    with open('config.json', 'w') as f:
        json.dump(config, f, indent=2)
```

## Testing

### Unit Tests

Create `test_pet_state.py`:
```python
import pytest
from pet_state import PetMoodEngine, Mood
import time

def test_feed():
    pet = PetMoodEngine()
    initial_hunger = pet.stats.hunger
    pet.feed()
    assert pet.stats.hunger < initial_hunger

def test_mood_happy():
    pet = PetMoodEngine()
    pet.stats.happiness = 100
    pet.stats.hunger = 100
    pet.stats.energy = 100
    pet._calculate_mood()
    assert pet.current_mood == Mood.HAPPY

def test_mood_grumpy():
    pet = PetMoodEngine()
    pet.stats.last_petted -= 2000  # 30+ minutes ago
    pet._calculate_mood()
    assert pet.current_mood == Mood.GRUMPY
```

Run with: `pytest test_pet_state.py -v`

### Manual Testing

**API Testing with curl:**
```bash
# Get pet state
curl http://localhost:5000/api/pet

# Feed pet
curl -X POST http://localhost:5000/api/pet/feed

# Check health
curl http://localhost:5000/api/health
```

**Display Testing:**
```bash
# Without hardware:
python3 display_controller.py
# Should show "[Display] Frame rendered: 250x122"

# With hardware:
# Should show animation on e-ink display
```

## Performance Optimization

### On Raspberry Pi 3B+

**Current bottlenecks:**
- Flask server initialization (~2-3 seconds)
- E-ink display refresh (~500ms per frame)
- SPI communication speed

**Optimization tips:**

1. **Reduce refresh rate:** Set `refresh_rate=1` (1 Hz)
2. **Use partial updates:** Only redraw changed areas of display
3. **Cache animations:** Pre-render sprites to PIL Images
4. **Async rendering:** Use threading to prevent blocking
5. **Minimize API calls:** Cache state locally on display controller

**Example: Partial Display Update**
```python
# Current: redraw entire screen
epd.display(buffer)

# Better: only update changed region
epd.display_partial(buffer, x, y, width, height)
```

## Debugging

### Enable Debug Mode in Web Dashboard
Press `Ctrl+Shift+D` to show debug panel with:
- Current API URL
- Last update timestamp
- All pet stats
- Server time

### Python Logging
```python
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
logger.debug(f"Pet mood: {pet.current_mood}")
```

### Display Output
On RPi, check logs:
```bash
tail -f pixelpet-display.log
# Look for frame render times and errors
```

## Deployment

### As a Systemd Service (Auto-start on Boot)

See `README.md` for setup instructions.

### Docker (Optional)

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python3", "app.py"]
```

Build and run:
```bash
docker build -t pixelpet .
docker run -p 5000:5000 pixelpet
```

## Resources

- **Waveshare Display**: https://github.com/waveshare/e-Paper
- **Flask Docs**: https://flask.palletsprojects.com
- **PIL/Pillow**: https://python-pillow.org
- **Raspberry Pi Docs**: https://www.raspberrypi.com/documentation/

## Contributing

Before submitting a PR:
1. Test all code paths
2. Add docstrings to new functions
3. Update README if adding features
4. Keep code style consistent
5. Run linter: `flake8 *.py`

---

Happy coding! 🎮✨
