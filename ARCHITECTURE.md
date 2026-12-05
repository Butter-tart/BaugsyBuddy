# PixelPet Architecture & System Design

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         YOUR COMPUTER / NETWORK                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│  ┌──────────────────────────────────┐  ┌──────────────────────────────┐ │
│  │   WEB BROWSER (Local or Remote)  │  │   OPTIONAL: Mobile Browser   │ │
│  │  http://localhost:5000           │  │                              │ │
│  │                                  │  │   Same web interface         │ │
│  │  - Pet Dashboard                 │  │   works on phones/tablets    │ │
│  │  - Action Buttons                │  │                              │ │
│  │  - Stats Visualization           │  └──────────────────────────────┘ │
│  │  - Debug Panel                   │                                   │
│  └────────────────┬─────────────────┘                                   │
│                   │                                                     │
│                   │ HTTP REST API (JSON)                               │
│                   │ Port 5000                                          │
│                   │                                                     │
├─────────────────────────────────────────────────────────────────────────┤
│                       RASPBERRY PI 3B+                                   │
│                      (Raspbian OS)                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │                     Flask Backend Server                           │ │
│  │                       (app.py)                                     │ │
│  │                                                                    │ │
│  │  ┌─────────────────────────────────────────────────────────────┐ │ │
│  │  │          REST API Endpoints                                 │ │ │
│  │  │  GET  /api/pet              → State JSON                   │ │ │
│  │  │  POST /api/pet/feed         → Feed action                 │ │ │
│  │  │  POST /api/pet/pet          → Pet action                  │ │ │
│  │  │  POST /api/pet/play         → Play action                 │ │ │
│  │  │  POST /api/pet/sleep        → Sleep action                │ │ │
│  │  │  POST /api/pet/reset        → Reset pet                   │ │ │
│  │  └─────────────────────────────────────────────────────────────┘ │ │
│  │                        ↓                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────┐ │ │
│  │  │          Pet State & Mood Engine (pet_state.py)            │ │ │
│  │  │                                                             │ │ │
│  │  │  - Mood Calculation                                         │ │ │
│  │  │  - Stat Tracking (hunger, energy, happiness)              │ │ │
│  │  │  - Action Processing (feed, pet, play, sleep)            │ │ │
│  │  │  - Persistence to pet_state.json                          │ │ │
│  │  └─────────────────────────────────────────────────────────────┘ │ │
│  │                        ↓                                           │ │
│  │  ┌─────────────────────────────────────────────────────────────┐ │ │
│  │  │       Persistent State Storage (pet_state.json)            │ │ │
│  │  │  Saves:                                                    │ │ │
│  │  │  - Mood, hunger, energy, happiness                        │ │ │
│  │  │  - Interaction timestamps                                 │ │ │
│  │  │  - Total stats (playtime, petting count)                 │ │ │
│  │  └─────────────────────────────────────────────────────────────┘ │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                           │
│                           ↓ Local Requests                              │
│                                                                           │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │                 Display Controller (display_controller.py)         │ │
│  │                                                                    │ │
│  │  ┌────────────────────────────────────────────────────────────┐  │ │
│  │  │  State Fetcher: GET /api/pet every 10 frames             │  │ │
│  │  └────────────────────────────────────────────────────────────┘  │ │
│  │                        ↓                                          │ │
│  │  ┌────────────────────────────────────────────────────────────┐  │ │
│  │  │  Animator (sprite_animator.py):                            │  │ │
│  │  │  - Frame-based animation system                            │  │ │
│  │  │  - 7 animation types (idle, bouncing, eating, etc)        │  │ │
│  │  │  - Updates every frame based on mood                       │  │ │
│  │  └────────────────────────────────────────────────────────────┘  │ │
│  │                        ↓                                          │ │
│  │  ┌────────────────────────────────────────────────────────────┐  │ │
│  │  │  PIL Image Renderer:                                       │  │ │
│  │  │  - Renders sprite ASCII to pixels                          │  │ │
│  │  │  - Draws stat bars (hunger, energy, happiness)            │  │ │
│  │  │  - Draws mood indicator & time                             │  │ │
│  │  │  - Creates 250x122 pixel image                             │  │ │
│  │  └────────────────────────────────────────────────────────────┘  │ │
│  │                        ↓                                          │ │
│  │  ┌────────────────────────────────────────────────────────────┐  │ │
│  │  │  Waveshare E-Paper Driver:                                 │  │ │
│  │  │  - Sends image to display via SPI                          │  │ │
│  │  │  - Handles partial updates for speed                       │  │ │
│  │  │  - Refresh rate: 1-2 Hz (configurable)                    │  │ │
│  │  └────────────────────────────────────────────────────────────┘  │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                           │
│                           ↓ SPI Bus                                     │
│                        (GPIO 11, 10, 8, 7)                              │
│                                                                           │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │            Waveshare V4 2.13" E-ink Display                        │ │
│  │  ┌────────────────────────────────────────────────────────────┐   │ │
│  │  │  Resolution: 250 × 122 pixels                              │   │ │
│  │  │  Refresh: ~500ms per full update                           │   │ │
│  │  │  Power: Very low when not updating                         │   │ │
│  │  │  Display Content:                                          │   │ │
│  │  │  - Pixel pet sprite with animation                         │   │ │
│  │  │  - Mood indicator & current time                           │   │ │
│  │  │  - Stats bars showing hunger/energy/happiness              │   │ │
│  │  └────────────────────────────────────────────────────────────┘   │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                           │
└─────────────────────────────────────────────────────────────────────────┘
```

## Data Flow Sequence

### User Interaction Flow

```
User clicks "Pet" in browser
        ↓
app.js calls POST /api/pet/pet
        ↓
Flask endpoint: pet_pet()
        ↓
pet.pet() in pet_state.py
        ↓
Increase happiness, record timestamp
        ↓
Recalculate mood
        ↓
Save to pet_state.json
        ↓
Return JSON response with new state
        ↓
app.js updates dashboard UI
        ↓
Display controller polls (next 10 frame cycle)
        ↓
Fetches /api/pet, gets new state
        ↓
Animator sets mood animation (bouncing/happy)
        ↓
PIL renders sprite + stats to image
        ↓
Sends to e-ink display via SPI
        ↓
Your pet shows happy bouncing animation!
```

### Continuous Display Update Loop

```
Display Controller Start
        ↓
Loop (every 500ms):
  ├─ Frame update (animation)
  │  └─ Animator.update()
  │     └─ Increment frame counter
  │
  ├─ Every 10 frames:
  │  └─ Fetch pet state from Flask API
  │     └─ Update animation based on mood
  │
  ├─ Render frame
  │  ├─ Draw sprite (ASCII → pixels)
  │  ├─ Draw stat bars
  │  ├─ Draw mood indicator
  │  └─ Draw time
  │
  └─ Display on e-ink
     └─ Via SPI (Raspberry Pi GPIO pins)
```

## Module Dependencies

```
app.py (Flask Server)
├── Requires: flask, flask-cors
├── Imports: pet_state.py
└── Uses: pet_state.json (persistence)

pet_state.py (Game Logic)
├── Requires: dataclasses, enum, time
├── Provides: PetMoodEngine, Mood enum
└── Outputs: JSON state dict

sprite_animator.py (Animation System)
├── Requires: enum, time
├── Provides: SpriteAnimator, AnimationType
└── Used by: display_controller.py

display_controller.py (Display Driver)
├── Requires: PIL (Pillow), requests, threading
├── Requires: waveshare_epd (for real hardware)
├── Imports: sprite_animator.py
├── Calls: Flask API (GET /api/pet)
└── Outputs: To e-ink display via SPI

index.html + app.js + style.css (Web Dashboard)
├── Served by: Flask (from root directory)
├── Calls: Flask API endpoints
├── Displays: Pet state, stats, mood
└── Accepts: User interactions (clicks)
```

## Mood Calculation Logic

```
Input: Current stats (hunger, energy, happiness)
       Time since last interaction

Average = (hunger + energy + happiness) / 300  [0-1 scale]

Decision Tree:
├─ if avg > 0.8 AND minutes_since_interaction < 5
│  └─ Mood = HAPPY 😄
│
├─ else if avg > 0.6 AND minutes_since_interaction < 15
│  └─ Mood = CONTENT 😊
│
├─ else if avg > 0.4 AND minutes_since_interaction < 30
│  └─ Mood = NEUTRAL 😐
│
├─ else if avg > 0.2 OR minutes_since_interaction < 60
│  └─ Mood = GRUMPY 😠
│
└─ else
   └─ Mood = SAD 😢

Result: Mood enum value
        Animation type suggestion
        Emoji display
```

## State Persistence

```
pet_state.json structure:
{
  "mood": "happy",
  "stats": {
    "hunger": 85.5,
    "energy": 92.0,
    "happiness": 95.0,
    "last_fed": 1702500000.0,
    "last_petted": 1702500120.0,
    "last_played": 1702500240.0,
    "total_playtime": 300,
    "total_pets": 15,
    "created_at": 1700000000.0
  },
  "last_interaction_minutes": 2.5,
  "timestamp": 1702500360.0
}
```

Loaded on app startup, updated after each action, human-readable JSON format.

## Performance Characteristics

### Raspberry Pi 3B+ Timing

```
Flask API Response:     ~50-100ms
Display Render:         ~200-300ms (PIL drawing)
E-ink SPI Transfer:     ~300-500ms (hardware limitation)
Total Display Refresh:  ~500-800ms (1-2 Hz refresh rate)

Memory Usage:
├─ Flask process:       ~40MB
├─ Display controller:  ~30MB
└─ Total:               ~70MB (comfortable on RPi with 1GB RAM)

CPU Usage:
├─ During display update: ~20-30%
└─ Idle:                 ~2-5%
```

### Web Dashboard

```
API Poll Rate:          1 per second (1000ms)
UI Update Rate:         Immediate on response
Animation Speed:        0.5s per frame (configurable)
Smooth Interaction:     Yes (responsive)
```

## Scaling Considerations

For future enhancements:

- **Multiple Pets**: Extend pet_state.py to PetManager class with pet list
- **Cloud Sync**: Add optional Firebase/AWS backend for state sync
- **Multi-user**: Add user authentication to Flask app
- **More Animations**: Animator already supports unlimited animation types
- **Higher Resolution**: Just update DISPLAY_WIDTH/HEIGHT constants
- **Color E-ink**: Modify PIL rendering for RGB mode

## Network Architecture

```
Local Network (Recommended for Gaming Sessions):
├─ Browser on PC/Phone: connects to RPi IP:5000
└─ All communication stays on local network

Over Internet (Advanced):
├─ RPi behind NAT router
├─ Port forwarding or reverse proxy (nginx)
└─ Access pet from anywhere
```

---

**This architecture is optimized for:**
- Low power consumption (e-ink display)
- Responsive user experience (fast API)
- Smooth animations (frame-based system)
- Persistent state (JSON storage)
- Easy customization (modular Python)
- Cross-platform access (web-based interface)

For detailed technical information, see `DEVELOPMENT.md`.
