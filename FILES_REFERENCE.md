# PixelPet - File Reference & Purpose

## 🎯 Quick File Reference

### Core Application Files (Do the work)

```
app.py
├─ Purpose: Flask REST API server
├─ What it does:
│  ├─ Runs on http://localhost:5000
│  ├─ Handles all pet actions (feed, pet, play, sleep)
│  ├─ Returns JSON state data
│  └─ Saves state to pet_state.json
├─ Key functions:
│  ├─ /api/pet → GET current state
│  ├─ /api/pet/feed → POST to feed
│  ├─ /api/pet/pet → POST to pet
│  ├─ /api/pet/play → POST to play
│  └─ /api/pet/sleep → POST to sleep
├─ Run: python3 app.py
└─ Size: 3 KB

pet_state.py
├─ Purpose: Pet mood engine & game logic
├─ Contains:
│  ├─ PetMoodEngine class (main logic)
│  ├─ Mood enum (happy, content, neutral, grumpy, sad)
│  ├─ PetStats dataclass (tracks all stats)
│  └─ Mood calculation algorithm
├─ Key methods:
│  ├─ feed() → Reduce hunger
│  ├─ pet() → Increase happiness
│  ├─ play() → Burn energy, boost happiness
│  ├─ sleep() → Restore energy
│  └─ _calculate_mood() → Determine current mood
├─ Used by: app.py, test.py
└─ Size: 5 KB

sprite_animator.py
├─ Purpose: Animation frame system
├─ Contains:
│  ├─ SpriteAnimator class
│  ├─ AnimationType enum (7 types)
│  └─ SPRITES dict (all animation frames)
├─ Key methods:
│  ├─ set_animation(type) → Change animation
│  ├─ update() → Advance to next frame
│  ├─ get_current_frame() → Get current sprite
│  └─ render_to_pixels() → Convert to pixel data
├─ Animation types:
│  ├─ IDLE, BOUNCING, EATING
│  ├─ SLEEPING, ANNOYED, SAD, HAPPY
│  └─ Easy to add more!
├─ Used by: display_controller.py
└─ Size: 7 KB

display_controller.py
├─ Purpose: E-ink display driver & renderer
├─ Responsibilities:
│  ├─ Fetch pet state from API
│  ├─ Update animation frames
│  ├─ Render PIL images
│  ├─ Draw pet sprite, stats, mood
│  ├─ Send to e-ink via SPI
│  └─ Run continuous display loop
├─ Key methods:
│  ├─ fetch_pet_state() → GET from API
│  ├─ render_frame() → Create PIL image
│  ├─ display_frame() → Send to e-ink
│  ├─ run() → Main loop
│  └─ run_async() → Background thread
├─ Used for: Waveshare display (RPi only)
└─ Size: 8 KB
```

### Web Dashboard Files (The interface)

```
index.html
├─ Purpose: Dashboard UI structure
├─ Contains:
│  ├─ Header with title
│  ├─ Pet display preview (simulates e-ink)
│  ├─ Pet status indicator
│  ├─ Stat bars (hunger, energy, happiness)
│  ├─ Action buttons (feed, pet, play, sleep)
│  ├─ Feedback message area
│  ├─ Pet stats display
│  └─ Debug panel (hidden, Ctrl+Shift+D)
├─ Served by: Flask (index.html served as root)
├─ Styling by: style.css
├─ Interaction via: app.js
└─ Size: 4 KB

app.js
├─ Purpose: Dashboard interactivity & API calls
├─ Main loop:
│  ├─ updatePetState() runs every 1000ms
│  ├─ Fetches /api/pet
│  ├─ Updates all UI elements
│  └─ Repeats continuously
├─ Event handlers:
│  ├─ Feed button → callAction('feed')
│  ├─ Pet button → callAction('pet')
│  ├─ Play button → callAction('play')
│  ├─ Sleep button → callAction('sleep')
│  └─ Reset button → resetPet()
├─ UI updates:
│  ├─ updateMoodDisplay()
│  ├─ updateStatsDisplay()
│  ├─ updateAnimationDisplay()
│  └─ updateInteractionTime()
├─ Debug features:
│  ├─ Ctrl+Shift+D → Toggle debug mode
│  └─ updateDebugInfo() shows real-time stats
└─ Size: 9 KB

style.css
├─ Purpose: Dashboard visual styling
├─ Design:
│  ├─ Retro 80s/90s pixel art aesthetic
│  ├─ Neon pink primary color (#FF6B9D)
│  ├─ Dark backgrounds (#2A2E43)
│  ├─ Responsive layout (mobile, tablet, PC)
│  └─ CSS animations & transitions
├─ Components:
│  ├─ Header (title + tagline)
│  ├─ Pet display preview (e-ink mockup)
│  ├─ Status indicators
│  ├─ Stat bars with colors
│  │  ├─ Hunger: Red (#FF6B6B)
│  │  ├─ Energy: Cyan (#4ECDC4)
│  │  └─ Happiness: Yellow (#FFE66D)
│  ├─ Action buttons (with hover/active states)
│  ├─ Feedback message area
│  ├─ Pet stats section
│  ├─ Debug panel (hidden by default)
│  └─ Footer
├─ Animations:
│  ├─ float - Pet bobbing up/down
│  ├─ fadeInOut - Message appearance
│  ├─ spin - Loading spinner
│  └─ Smooth transitions on stat updates
└─ Size: 7 KB
```

### Configuration & Support Files

```
requirements.txt
├─ Purpose: Python package list for pip
├─ Packages needed:
│  ├─ Flask==2.3.0 (web server)
│  ├─ flask-cors==4.0.0 (enable CORS)
│  ├─ Pillow==10.0.0 (image rendering)
│  ├─ RPi.GPIO==0.7.0 (Raspberry Pi GPIO)
│  ├─ requests==2.31.0 (HTTP calls)
│  └─ waveshare-epd (display driver - install separately on RPi)
├─ Usage: pip3 install -r requirements.txt
└─ Size: 0.4 KB

start.sh
├─ Purpose: Convenient startup script (bash)
├─ Usage:
│  ├─ ./start.sh foreground → Run API in foreground
│  ├─ ./start.sh background → Run both services
│  └─ ./start.sh dev → Development mode with logging
├─ Features:
│  ├─ Checks for Python 3
│  ├─ Verifies dependencies
│  ├─ Starts services
│  ├─ Shows helpful output
│  └─ Handles errors gracefully
├─ Works on: Linux, macOS, WSL, Raspberry Pi
└─ Size: 3 KB

test.py
├─ Purpose: Comprehensive test suite
├─ Test categories:
│  ├─ Unit tests (pet logic)
│  │  ├─ Pet initialization
│  │  ├─ Feed/pet/play/sleep actions
│  │  ├─ Mood calculation
│  │  ├─ State serialization
│  │  ├─ Animation system
│  │  └─ Sprite rendering
│  ├─ Integration tests (Flask API)
│  │  ├─ /api/pet endpoint
│  │  ├─ /api/pet/feed endpoint
│  │  ├─ /api/pet/pet endpoint
│  │  ├─ /api/pet/play endpoint
│  │  └─ /api/pet/sleep endpoint
│  ├─ Performance tests
│  │  ├─ State update speed
│  │  ├─ Animation frame updates
│  │  └─ Flask response time
│  └─ File validation tests
├─ Run: python3 test.py
├─ Output:
│  ├─ Color-coded results (green=pass, red=fail)
│  ├─ Summary statistics
│  └─ Detailed error messages
├─ Contains: 40+ test cases
└─ Size: 12 KB
```

### Documentation Files (Learn how to use it)

```
GETTING_STARTED.md ⭐ START HERE!
├─ Purpose: Quick introduction & setup guide
├─ Covers:
│  ├─ What you got
│  ├─ Hardware requirements
│  ├─ Quick start (5 min)
│  ├─ Raspberry Pi setup (20 min)
│  ├─ Usage & gameplay
│  ├─ Customization ideas
│  ├─ Troubleshooting
│  └─ Future enhancements
├─ Read time: 10 minutes
└─ Size: 9 KB

README.md (COMPREHENSIVE DOCUMENTATION)
├─ Purpose: Full project documentation
├─ Sections:
│  ├─ Feature overview
│  ├─ Hardware requirements
│  ├─ Detailed software setup
│  ├─ Running locally & on RPi
│  ├─ Usage guide
│  ├─ Configuration options
│  ├─ Customization guide
│  ├─ Troubleshooting (detailed)
│  ├─ Running as a service
│  ├─ Project structure
│  ├─ Performance tips
│  ├─ Future enhancements
│  └─ Contributing guidelines
├─ Read time: 30 minutes
└─ Size: 8 KB

QUICKREF.md (COMMAND REFERENCE)
├─ Purpose: Quick commands & tips
├─ Covers:
│  ├─ One-line quick start
│  ├─ All commands
│  ├─ All API endpoints
│  ├─ Mood states chart
│  ├─ Keyboard shortcuts
│  ├─ Project file overview
│  ├─ Troubleshooting quick fix
│  ├─ Configuration options
│  ├─ Tips & tricks
│  └─ Resources
├─ Read time: 5 minutes
├─ Perfect for: Quick lookup
└─ Size: 5 KB

DEVELOPMENT.md (FOR CUSTOMIZATION)
├─ Purpose: Development guide for coders
├─ Covers:
│  ├─ Project overview & architecture
│  ├─ Development setup
│  ├─ Code walkthrough (each module)
│  ├─ Common development tasks
│  ├─ How to add features
│  ├─ Testing & debugging
│  ├─ Performance optimization
│  ├─ Deployment options
│  └─ Resources & references
├─ Read time: 30 minutes
├─ Perfect for: Extending the project
└─ Size: 12 KB

ARCHITECTURE.md (SYSTEM DESIGN)
├─ Purpose: Understand the design
├─ Contains:
│  ├─ System architecture diagram
│  ├─ Data flow sequences
│  ├─ Module dependencies
│  ├─ Mood calculation logic
│  ├─ State persistence format
│  ├─ Performance characteristics
│  ├─ Scaling considerations
│  └─ Network architecture
├─ Read time: 20 minutes
├─ Perfect for: Understanding internals
└─ Size: 18 KB

DASHBOARD_GUIDE.md (UI/UX WALKTHROUGH)
├─ Purpose: Visual guide to dashboard
├─ Shows:
│  ├─ Dashboard layout (ASCII art)
│  ├─ Mood display states
│  ├─ Interactive elements (buttons, bars)
│  ├─ Color scheme & aesthetics
│  ├─ Responsive design breakdown
│  ├─ Animations & effects
│  ├─ Interactive flow walkthrough
│  ├─ Easter eggs
│  ├─ Browser compatibility
│  └─ Accessibility features
├─ Read time: 15 minutes
├─ Perfect for: Visual learners
└─ Size: 13 KB

INDEX.md (PROJECT INDEX)
├─ Purpose: Overview & file reference
├─ Contains:
│  ├─ What is this?
│  ├─ All files with purposes
│  ├─ Quick start options
│  ├─ Documentation map
│  ├─ Architecture overview
│  ├─ Feature checklist
│  ├─ Next steps
│  └─ Support resources
├─ Read time: 10 minutes
├─ Perfect for: Getting oriented
└─ Size: 9 KB

PROJECT_COMPLETE.md (COMPLETION SUMMARY)
├─ Purpose: Summarize what you got
├─ Lists:
│  ├─ All files created
│  ├─ Features implemented
│  ├─ Getting started options
│  ├─ Documentation map
│  ├─ Project statistics
│  ├─ Customization options
│  ├─ Quality checklist
│  ├─ Bonus features
│  ├─ FAQs
│  ├─ Learning resources
│  └─ Next steps
├─ Read time: 15 minutes
├─ Perfect for: Overview
└─ Size: 12 KB

ARCHITECTURE.md (THIS FILE)
└─ File reference & quick links
  └─ Read time: 10 minutes
  └─ Perfect for: Finding stuff
  └─ Size: varies
```

---

## 📖 Reading Order by Goal

### "I want to get it running NOW!"
1. GETTING_STARTED.md (5 min)
2. Run: `python3 app.py`
3. Done! Open http://localhost:5000

### "I want to understand what I got"
1. This file (you're reading it!)
2. PROJECT_COMPLETE.md
3. ARCHITECTURE.md

### "I want to customize it"
1. DEVELOPMENT.md
2. Find the file section below
3. Edit and test

### "I want to understand everything"
1. GETTING_STARTED.md
2. README.md
3. ARCHITECTURE.md
4. DEVELOPMENT.md
5. DASHBOARD_GUIDE.md

### "I'm stuck"
1. QUICKREF.md (commands)
2. README.md (troubleshooting)
3. Run `python3 test.py` (diagnostics)

---

## 🔍 Find What You Need

**Want to modify...**

| Item | File to Edit | Line # | What to Change |
|------|-------------|--------|-----------------|
| Pet display color | style.css | 2-11 | --primary color |
| Animation speed | sprite_animator.py | 48 | frame_duration |
| Display refresh rate | display_controller.py | 42 | refresh_rate param |
| Mood thresholds | pet_state.py | 94-105 | if/elif conditions |
| Pet sprites | sprite_animator.py | 32-180 | SPRITES dict |
| Feed amount | pet_state.py | 44 | -30 value |
| Dashboard title | index.html | 1 | <title> tag |
| Button layout | index.html | 60-70 | grid layout |
| Dashboard text | app.js | Various | Hardcoded strings |

---

## 💡 Tips for Navigation

**Looking for something?**
1. Check INDEX.md (this file)
2. Use Ctrl+F to search
3. Check the filename (usually descriptive)
4. Read the docstrings in Python files

**Want to understand code?**
1. Read the file docstring (top)
2. Look for class/function docstrings
3. Check inline comments
4. See examples in test.py

**Need help?**
1. Check QUICKREF.md
2. See README.md troubleshooting
3. Run `python3 test.py`
4. Enable debug mode (Ctrl+Shift+D)

---

**Everything is documented and organized. Happy coding! 🎮✨**
