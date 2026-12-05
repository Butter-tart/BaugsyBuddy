# PixelPet Web Dashboard - Visual Guide

## Dashboard Screenshot (ASCII Art)

```
╔═══════════════════════════════════════════════════════════════════╗
║                     🎮 PixelPet 🎮                               ║
║           Your retro gaming buddy on e-ink                       ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║   ┌─────────────────────────────────────────────────────────┐   ║
║   │                                                         │   ║
║   │                    [E-INK DISPLAY PREVIEW]            │   ║
║   │                                                         │   ║
║   │        😊  Mood: Content              14:32            │   ║
║   │                                                         │   ║
║   │                        🐱                              │   ║
║   │                        💫                              │   ║
║   │                        🐾                              │   ║
║   │                                                         │   ║
║   │        ■■■■■■■■ ■■■■■■■■ ■■■■■■■■ ■■■■■■■           │   ║
║   │        (Hunger) (Energy) (Happiness)                   │   ║
║   │                                                         │   ║
║   └─────────────────────────────────────────────────────────┘   ║
║                                                                   ║
║   😊 Content | Last pet: 2 minutes ago                           ║
║                                                                   ║
║   ┌─────────────────────────────────────────────────────────┐   ║
║   │ Hunger        [█████                           ]  50%   │   ║
║   │ Energy        [████████████                   ]  75%   │   ║
║   │ Happiness     [██████████████                ]  85%   │   ║
║   └─────────────────────────────────────────────────────────┘   ║
║                                                                   ║
║   ┌──────────────┬──────────────┬──────────────┬──────────────┐  ║
║   │  🍖 FEED     │  🤚 PET      │  🎮 PLAY     │  😴 SLEEP    │  ║
║   └──────────────┴──────────────┴──────────────┴──────────────┘  ║
║                                                                   ║
║   "Purr! 🐱" ← Feedback message                                 ║
║                                                                   ║
║   ┌─────────────────────────────────────────────────────────┐   ║
║   │ Pet Stats                                               │   ║
║   │ Total Pets: 47                                          │   ║
║   │ Total Playtime: 15m 32s                                 │   ║
║   │ Created: 2024-12-01                                     │   ║
║   └─────────────────────────────────────────────────────────┘   ║
║                                                                   ║
║   Made with 💖 for coworking and coding sessions                ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
```

## Mood Display States

### 😄 HAPPY (Fresh Interaction)
```
Just petted or played with
Recent care: Yes
Display shows: Bouncing animation, happy expression
Stats: All high
Lifespan: 5 minutes
```

### 😊 CONTENT (Recently Cared For)
```
Had interaction 5-15 minutes ago
Display shows: Idle, peaceful animation
Stats: Good
Lifespan: 10 minutes
```

### 😐 NEUTRAL (Normal)
```
No recent interaction (15-30 minutes)
Display shows: Normal stance
Stats: Moderate
Lifespan: 15 minutes
```

### 😠 GRUMPY (Neglected!)
```
No interaction for 30+ minutes
Display shows: Annoyed expression, slow movement
Stats: Declining
Lifespan: Until you pet them!
Comeback: Pet once to return to neutral
```

### 😢 SAD (Severely Neglected)
```
No interaction for 60+ minutes
Display shows: Sad slump, eyes down
Stats: Low across the board
Lifespan: Until you care for them
Message: "I miss you..." 
Comeback: Multiple interactions needed to restore happiness
```

---

## Interactive Elements

### Action Buttons

```
┌──────────────────────────────────────────────────────┐
│                                                      │
│    🍖 FEED                   🤚 PET                 │
│    └─→ Reduces hunger        └─→ Most important!    │
│        -30 hunger points          +15 happiness     │
│        Lasts ~5 min               Counts: Total pets│
│                                                      │
│    🎮 PLAY                   😴 SLEEP                │
│    └─→ Burns energy          └─→ Restores energy   │
│        -20 energy             +100 energy          │
│        +25 happiness          Used to reset tired   │
│        Counts: Playtime        pet after play       │
│                                                      │
└──────────────────────────────────────────────────────┘
```

### Stat Bars

Each bar shows current value 0-100:

```
Hunger Bar:     ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
                (Red gradient) - Pet gets grumpy if too hungry

Energy Bar:     ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
                (Cyan gradient) - Depletes when playing

Happiness Bar:  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
                (Yellow gradient) - Most important for mood!
```

### Debug Panel (Press Ctrl+Shift+D)

```
┌─────────────────────────────────────┐
│ [DEBUG MODE]                        │
├─────────────────────────────────────┤
│ API URL: http://localhost:5000      │
│ Last Update: 14:32:45               │
│ Mood: content                       │
│ Animation: idle                     │
│ Hunger: 50.3                        │
│ Energy: 75.1                        │
│ Happiness: 85.4                     │
│ Last Interaction (min): 2.1         │
│ Server Time: 14:32:50               │
│                                     │
│ [Reset Pet] [Refresh State]         │
└─────────────────────────────────────┘
```

---

## Color Scheme

### Retro 80s/90s Aesthetic

```
Primary Colors:
  #FF6B9D - Neon Pink (main accent)
  #C06C84 - Secondary purple
  #6C5B7B - Dark purple
  #2A2E43 - Very dark background
  #3F4555 - Dark background
  #D4D4D4 - Light text
  #FFFFFF - Bright text

Stat Colors:
  Hunger:    #FF6B6B (Red)     ░░░░░░░░
  Energy:    #4ECDC4 (Cyan)    ░░░░░░░░
  Happiness: #FFE66D (Yellow)  ░░░░░░░░
```

### Font

```
Main Font: "Press Start 2P" (8-bit style)
Fallback: Courier New monospace
Effect: Text shadow for retro glow
        2px drop shadow + 4px offset shadow
```

---

## Responsive Design

### Large Screen (PC/Monitor)

```
Full dashboard: 800px wide
Grid layout: 2 columns for action buttons
Stats: Full width bars
Display preview: Large showcase
```

### Medium Screen (Tablet)

```
Responsive: 90% width
Grid layout: Adapts gracefully
Display preview: Medium size
Touch-friendly buttons
```

### Small Screen (Mobile)

```
Responsive: 95% width
Grid layout: 1 column (stacked buttons)
Display preview: Smaller but functional
Large touch targets
Optimized scrolling
```

---

## Animations & Effects

### Button Interactions

```
Hover State:
  ┌──────────────┐
  │   🍖 FEED    │  ← Raised 2px with shadow
  └──────────────┘

Click State:
  ┌──────────────┐
  │   🍖 FEED    │  ← Pressed down, smaller shadow
  └──────────────┘

Disabled State:
  ┌──────────────┐
  │   🍖 FEED    │  ← Faded out, cursor: not-allowed
  └──────────────┘
```

### Stat Bar Animation

```
When updating:
  Old value: ████████░░░░░░░░░░░░  60%
                    ↓ (0.3s transition)
  New value: ██████████░░░░░░░░░░  70%
  
Smooth linear animation with CSS transitions
```

### Message Feedback

```
Action Feedback:
  "Nom nom! 😋" appears below buttons
  Fades in quickly → stays visible → fades out
  Duration: 2 seconds total
  Color: Primary neon pink
```

### Display Preview

```
Animated Sprite:
  Pet bobs up and down continuously
  @keyframes float: 2s ease-in-out loop
  Movement: ±5px vertical

Time Display:
  Updates every second
  HH:MM:SS format
  Positioned top-right
```

---

## Interactive Flow

### Typical User Session

```
1. Open Dashboard (http://localhost:5000)
   ↓ Loads HTML, fetches initial pet state
   
2. See Your Pet
   ↓ Displays current mood, stats
   
3. Click Action Button
   ↓ Shows loading state
   ↓ Sends POST to API
   
4. See Feedback
   ↓ Message appears (e.g., "Purr! 🐱")
   ↓ Stats update with animation
   ↓ Pet mood changes if needed
   
5. Observe Display
   ↓ E-ink display updates (on RPi)
   ↓ Animation changes based on action
   ↓ Stats bars update
   
6. Repeat or Leave
   ↓ Pet keeps living in background
   ↓ State persists to disk
   ↓ Can check anytime
```

---

## Easter Eggs

```
Ctrl+Shift+D  - Toggle debug panel (shows real-time stats)
Reset Button  - Gives pet complete reset (dev feature)
```

---

## User Experience Goals

✅ **Intuitive** - Single click to interact
✅ **Rewarding** - Immediate visual feedback
✅ **Cute** - Retro pixel art aesthetic
✅ **Addictive** - Want to check on pet often
✅ **Relaxing** - Watching pet animations is meditative
✅ **Engaging** - Mood system encourages interaction

---

## Technical Notes

### Performance
- **API Response**: <100ms
- **UI Update**: Instant
- **Animation Smooth**: 60fps via CSS
- **Display Update**: ~500ms (e-ink limitation)

### Accessibility
- **Keyboard**: Tab to navigate, Enter to click
- **Mobile**: Touch-friendly buttons
- **Colors**: High contrast for visibility
- **Font**: Readable "Press Start 2P" at all sizes

### Browser Compatibility
- Chrome/Chromium ✓
- Firefox ✓
- Safari ✓
- Edge ✓
- Mobile browsers ✓

---

**Next Step**: Run `python3 app.py` and open http://localhost:5000 to see it in action!
