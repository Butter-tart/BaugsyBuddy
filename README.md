# BaugsyBuddy

A little pixel coworker for a Raspberry Pi 3B+ and Waveshare 2.13-inch V4
black-and-white e-paper display. Feed, pet, play, or rest from a browser.
Your buddy never dies; it gets grumpy after a long time without care.
Fullness and happiness decrease over time; energy recovers over time.
The screen shows an ASCII-style cat with mood and care reactions; its small
movements and effects change at the display's refresh pace.

## Set up on Raspberry Pi OS

These commands use the repository at `~/BaugsyBuddy`. If yours is elsewhere,
change the `cd` command. Run them on the Pi:

```bash
sudo apt update
sudo apt install -y git python3-pip python3-venv python3-gpiozero python3-spidev python3-rpi.gpio
cd ~/BaugsyBuddy
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Enable SPI using `sudo raspi-config` -> Interface Options -> SPI, then reboot
if prompted. Connect the display following Waveshare's instructions.

Install the official driver source once (if `~/e-Paper` already exists, use
that checkout instead of cloning over it):

```bash
cd ~
git clone https://github.com/waveshareteam/e-Paper.git
```

## Run

From the project directory on the Pi:

```bash
cd ~/BaugsyBuddy
source .venv/bin/activate
python app.py
```

Open `http://<pi-ip>:8765` from your PC; find the Pi's address with
`hostname -I`. In a **second** Pi terminal, start the display:

```bash
cd ~/BaugsyBuddy
source .venv/bin/activate
export PYTHONPATH="$HOME/e-Paper/RaspberryPi_JetsonNano/python/lib${PYTHONPATH:+:$PYTHONPATH}"
python display_controller.py
```

Alternatively, `bash start.sh` starts both processes in one terminal.
Press Ctrl+C to stop; the display retains its last image. The driver must
match the monochrome **2.13-inch V4** panel, not other revisions or colors.

The panel uses a partial refresh roughly every 10 seconds and a full refresh
after every 10 updates to limit ghosting. E-paper is not a video display:
motion is intentionally slow, and ghosting and flashing can still occur.
Check the manufacturer's guidance for your panel and stop the display if it
shows excessive ghosting. The hardware has not been tested in this workspace.

For a hardware-free sample, run `python display_controller.py --preview preview.png`.
Run automated tests with `python -m unittest test`.

The web server is intended for a trusted local network only. It has no login;
anyone with network access can control or reset the pet. Do not expose port
8765 to the internet. State is saved in `pet_state.json` in the project folder.

**Note:** the other guides in this repository were generated for an earlier
prototype and contain inaccurate instructions. Use this README instead.
