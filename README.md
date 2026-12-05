# PixelPet - Retro Pixel Pet for Raspberry Pi

A cute retro pixel pet that lives on your Waveshare e-ink display while you work or game! Control it via a web app to feed, pet, and play with your digital buddy. The pet's mood changes based on how well you care for it.

## Features

✨ **Mood System**: Pet mood changes from happy → content → neutral → grumpy → sad based on care frequency
🎮 **Animated Sprites**: Multiple frame animations for different moods and actions
🌐 **Web Interface**: Beautiful retro-styled web dashboard to interact with your pet
📊 **Stats Tracking**: Hunger, Energy, Happiness metrics with visual indicators
🕐 **Always-On Display**: Runs on e-ink for low power consumption during gaming/work sessions
💾 **Persistent State**: Pet state saved to disk between sessions

## Hardware Requirements

- **Raspberry Pi 3B+** (or newer)
- **Waveshare V4 2.13" e-ink display** (250×122px)
- **Micro SD card** (8GB+)
- **Power supply** for RPi

## Software Setup

### 1. Install Raspberry Pi OS

```bash
# Download Raspberry Pi Imager and flash your SD card
# https://www.raspberrypi.com/software/

# SSH into your Pi
ssh pi@raspberrypi.local
```

### 2. Update System

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install -y python3-pip python3-dev git
```

### 3. Install Waveshare E-Paper Display Library

```bash
# Clone the waveshare repository
cd ~
git clone https://github.com/waveshare/e-Paper.git
cd e-Paper/RaspberryPi_JetsonNano/python/

# Install dependencies
sudo apt install -y python3-pil python3-dev python3-smbus-cffi libopenjp2-7 libtiff5

# Install the library
sudo python3 setup.py install

# Or use pip
pip3 install waveshare-epd
```

### 4. Enable SPI Interface

```bash
sudo raspi-config
# Navigate to: Interfacing Options → SPI → Enable
# Then Reboot
```

### 5. Clone PixelPet Repository

```bash
cd ~
git clone https://github.com/yourusername/pixelpet.git
cd pixelpet
```

### 6. Install Python Dependencies

```bash
pip3 install -r requirements.txt
```

### 7. Test Display Connection

```bash
python3 -c "
from waveshare_epd import epd2in13_V4
epd = epd2in13_V4.EPD()
epd.init()
print('Display initialized successfully!')
epd.sleep()
"
```

## Running PixelPet

### On Your PC (Web Interface)

```bash
# Start the Flask backend API server
python3 app.py
# Server runs on http://localhost:5000
```

### On Raspberry Pi (Display)

```bash
# Terminal 1: Start Flask backend
python3 app.py

# Terminal 2: Start display controller
python3 display_controller.py
# This will continuously display your pet on the e-ink screen
```

### Accessing the Web Dashboard

Open your browser and navigate to:
```
http://<raspberry-pi-ip>:5000
```

Or from your PC if running locally:
```
http://localhost:5000
```

## Usage

**Web Dashboard Actions:**
- 🍖 **Feed**: Reduces hunger (pet becomes grumpy if hungry)
- 🤚 **Pet**: Increases happiness (most important for mood!)
- 🎮 **Play**: Burns energy, increases happiness
- 😴 **Sleep**: Fully restores energy

**Pet Mood States:**
- 😄 **Happy**: Just petted, well-fed, well-rested
- 😊 **Content**: Recently cared for
- 😐 **Neutral**: Normal, stable
- 😠 **Grumpy**: Neglected for 30+ minutes
- 😢 **Sad**: Severely neglected, 60+ minutes without care

**Debug Mode:**
Press `Ctrl+Shift+D` in the web dashboard to show debug info panel

## Configuration

Edit `app.py` or `display_controller.py` to customize:

```python
# Display refresh rate (Hz)
controller = DisplayController(refresh_rate=2)  # 0.5-5 Hz recommended

# Display stats update frequency
# Currently updates pet state every 10 frames

# Mood calculation parameters
# Edit `pet_state.py` to adjust hunger/energy/happiness degradation rates
```

## Customization

### Adding New Sprites

Edit `sprite_animator.py` to add new animations:

```python
SPRITES = {
    AnimationType.YOUR_NEW_ANIMATION: [
        # Frame 1
        ["  XX  ", " XXXX ", "...", ...],
        # Frame 2
        ["  XX  ", " X  X ", "...", ...],
        # etc
    ]
}
```

### Changing Colors/Mood Thresholds

Edit `pet_state.py` - `_calculate_mood()` method:

```python
if avg_stat > 0.8 and minutes_since_interaction < 5:
    self.current_mood = Mood.HAPPY
# Adjust thresholds here
```

### Web Dashboard Styling

Modify `style.css` to customize the aesthetic:

```css
:root {
    --primary: #FF6B9D;      /* Main accent color */
    --bg-dark: #2A2E43;      /* Dark background */
    /* ... etc ... */
}
```

## Troubleshooting

### "Cannot connect to display"
- Make sure SPI is enabled: `sudo raspi-config`
- Check display ribbon cable is firmly connected
- Run test: `python3 display_test.py`

### "Cannot connect to Flask server"
- Make sure Flask is running: `python3 app.py`
- Check firewall: `sudo ufw allow 5000`
- Verify IP address: `hostname -I`

### "Display updates are flickering"
- Reduce refresh rate: `refresh_rate=1`
- Increase frame duration in `sprite_animator.py`

### "Pet state resets on reboot"
- Check that `pet_state.json` has write permissions
- Ensure `/tmp` has enough space

## Running as a Service (Optional)

Create a systemd service to auto-start PixelPet:

```bash
# Backend service
sudo nano /etc/systemd/system/pixelpet-api.service
```

```ini
[Unit]
Description=PixelPet API Backend
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/pixelpet
ExecStart=/usr/bin/python3 /home/pi/pixelpet/app.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable pixelpet-api
sudo systemctl start pixelpet-api
```

## Project Structure

```
pixelpet/
├── app.py                      # Flask backend API
├── pet_state.py               # Mood/state engine
├── display_controller.py       # RPi e-ink display controller
├── sprite_animator.py         # Animation frame system
├── index.html                 # Web dashboard
├── style.css                  # Dashboard styling
├── app.js                     # Dashboard interactivity
├── requirements.txt           # Python dependencies
├── pet_state.json            # Persistent pet state
└── README.md                 # This file
```

## Performance Tips

**For Best Results on RPi 3B+:**

1. Use a lightweight OS: **Raspberry Pi OS Lite**
2. Disable GUI desktop to save RAM
3. Set display refresh to 1-2 Hz
4. Run Flask with single worker thread
5. Consider overclocking (carefully!) for smoother animations

## Future Enhancements

- 🎨 Color e-ink display support
- 📱 Mobile app (native iOS/Android)
- 🌐 Cloud sync for pet state
- 🎵 Sound effects (buzzer)
- 🎯 Achievement system
- 🏠 Pet house customization
- 🌡️ Temperature/humidity integration
- 📸 Camera interactions

## License

MIT License - Feel free to modify and share!

## Contributing

Pull requests welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Test thoroughly
4. Submit a PR with description

## Community

Join us on:
- Discord: [PixelPet Community](https://discord.gg/pixelpet)
- GitHub Issues: [Bug reports & feature requests](https://github.com/yourusername/pixelpet/issues)
- Reddit: [r/PixelPet](https://reddit.com/r/pixelpet)

---

**Made with 💖 for coworking and coding sessions**

*Your retro pixel pet is waiting to be your gaming buddy!*
