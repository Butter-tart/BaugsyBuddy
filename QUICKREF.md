# PixelPet Quick Reference

## Quick Start (60 seconds)

```bash
# 1. Install dependencies
pip3 install -r requirements.txt

# 2. Start the backend
python3 app.py

# 3. Open browser
# http://localhost:5000
```

## Commands

| Command | What it does |
|---------|-------------|
| `python3 app.py` | Start Flask backend API |
| `python3 display_controller.py` | Start e-ink display controller |
| `python3 test.py` | Run test suite |
| `./start.sh foreground` | Start API in foreground |
| `./start.sh background` | Start both services |
| `./start.sh dev` | Development mode with logging |

## API Endpoints

```
GET  http://localhost:5000/api/pet           → Pet state
POST http://localhost:5000/api/pet/feed      → Feed pet
POST http://localhost:5000/api/pet/pet       → Pet the pet
POST http://localhost:5000/api/pet/play      → Play with pet
POST http://localhost:5000/api/pet/sleep     → Sleep
POST http://localhost:5000/api/pet/reset     → Reset pet
GET  http://localhost:5000/api/health        → Health check
```

## Mood States

```
😄 Happy    → Just petted, well cared for
😊 Content  → Recently cared for
😐 Neutral  → Normal, hasn't been neglected
😠 Grumpy   → Neglected 30+ minutes
😢 Sad      → Severely neglected 60+ minutes
```

## Web Dashboard Keys

| Shortcut | Action |
|----------|--------|
| `Ctrl+Shift+D` | Toggle debug mode |
| Button clicks | Pet actions |

## Project Files

```
pixelpet/
├── app.py                    ← Main API server
├── pet_state.py             ← Mood/state engine
├── sprite_animator.py       ← Animation system
├── display_controller.py    ← E-ink display driver
├── index.html               ← Web dashboard
├── style.css                ← Dashboard styling
├── app.js                   ← Dashboard interaction
├── test.py                  ← Test suite
├── requirements.txt         ← Python dependencies
├── start.sh                 ← Startup script
├── README.md                ← Full documentation
└── DEVELOPMENT.md           ← Dev guide
```

## Raspberry Pi Setup

```bash
# 1. Enable SPI
sudo raspi-config
# → Interfacing Options → SPI → Enable

# 2. Install display driver
pip3 install waveshare-epd

# 3. Test display
python3 -c "from waveshare_epd import epd2in13_V4; epd = epd2in13_V4.EPD(); epd.init(); print('OK'); epd.sleep()"

# 4. Run PixelPet
python3 app.py

# 5. In another terminal
python3 display_controller.py
```

## Troubleshooting

### "Cannot connect to server"
```bash
# Check if Flask is running
curl http://localhost:5000/api/health

# Check if port is in use
sudo lsof -i :5000
```

### "Display not found"
```bash
# Check SPI is enabled
ls /dev/spidev*

# Test display library
python3 -c "from waveshare_epd import epd2in13_V4; print('OK')"
```

### "Port already in use"
```bash
# Kill process using port 5000
sudo lsof -ti:5000 | xargs kill -9

# Or use a different port
# Edit app.py: app.run(port=5001)
```

## Configuration

**Display Refresh Rate** (in `display_controller.py`):
```python
DisplayController(refresh_rate=2)  # Hz (1-5 recommended)
```

**Mood Thresholds** (in `pet_state.py`):
```python
def _calculate_mood(self):
    # Edit these values:
    if avg_stat > 0.8 and minutes < 5:
        self.current_mood = Mood.HAPPY
    # ...
```

**Web Colors** (in `style.css`):
```css
:root {
    --primary: #FF6B9D;      /* Main color */
    --bg-dark: #2A2E43;      /* Background */
    --stat-hunger: #FF6B6B;  /* Hunger bar */
}
```

## Tips & Tricks

**Show Real-Time Logs**
```bash
# Terminal 1
tail -f pixelpet-api.log

# Terminal 2
tail -f pixelpet-display.log
```

**Use Tmux for Easy Management**
```bash
./start.sh dev
# Automatically starts in tmux session

# Attach
tmux attach -t pixelpet
```

**Run at Startup (Systemd)**
See README.md for full setup

**Test Without Hardware**
```bash
python3 display_controller.py
# Shows "[Display] Frame rendered" without actual display
```

**Debug Mode in Browser**
Press `Ctrl+Shift+D` for real-time stats

## Resources

- **Full README**: Read README.md
- **Development Guide**: Read DEVELOPMENT.md
- **Test Suite**: Run `python3 test.py`
- **Display Library**: https://github.com/waveshare/e-Paper
- **Flask Docs**: https://flask.palletsprojects.com
- **Raspberry Pi Setup**: https://www.raspberrypi.com/software/

---

**Happy PixelPetting! 🎮✨**
