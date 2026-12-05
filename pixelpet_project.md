# PixelPet - Retro Pixel Pet for Raspberry Pi e-ink Display

## Project Structure
```
pixelpet/
├── backend/
│   ├── app.py              # Flask API server
│   ├── pet_state.py        # Pet mood & state logic
│   ├── config.py           # Configuration
│   └── requirements.txt
├── display/
│   ├── display_controller.py  # RPi e-ink display controller
│   ├── sprite_animator.py     # Animation engine
│   ├── assets/
│   │   └── sprites/           # PNG sprite sheets
│   └── requirements.txt
├── web/
│   ├── index.html          # Web dashboard
│   ├── style.css
│   └── app.js
└── README.md
```

## Key Components

### 1. Pet State System
- Mood levels: Happy → Neutral → Grumpy → Sad
- Stats: hunger, energy, happiness, last_interaction_minutes_ago
- Automatic degradation over time
- Care actions: pet(), feed(), play(), sleep()

### 2. Sprite Animation System
- Frame-based animation (4-8 frames per action)
- Idle animations loop continuously
- Reaction animations (happy bounce, sad slump, eating, etc.)
- Smooth transitions on e-ink with partial updates

### 3. Display Refresh Strategy
- Continuous refresh every 1-2 seconds for animations
- Partial screen updates to reduce flicker
- Mood indicator bar
- Current time display

### 4. Web Interface
- Pet care action buttons
- Stat visualization
- Pet mood indicator
- Simple, retro aesthetic
- Mobile-friendly for phone/tablet

## Technical Specs
- Raspberry Pi 3B+ running Raspbian Lite
- Waveshare V4 2.13" e-ink display (250x122px)
- Python 3.7+
- Flask for backend API
- RPi.GPIO or similar for display control
