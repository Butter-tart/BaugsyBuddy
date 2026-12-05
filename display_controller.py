"""Render the buddy on a Waveshare 2.13-inch V4 monochrome display."""
import argparse
import logging
import time
from datetime import datetime

import requests
from PIL import Image, ImageDraw

from sprite_animator import SpriteAnimator

LOG = logging.getLogger("baugsybuddy.display")
REFRESH_SECONDS = 10
FULL_REFRESH_EVERY = 10


class DisplayController:
    def __init__(self, epd=None, api_url="http://127.0.0.1:8765"):
        self.epd = epd
        self.api_url = api_url
        self.animator = SpriteAnimator()
        self.refreshes = 0

    def fetch_pet_state(self):
        response = requests.get(f"{self.api_url}/api/pet", timeout=5)
        response.raise_for_status()
        return response.json()

    def render_frame(self, state):
        image = Image.new("1", (250, 122), 1)
        draw = ImageDraw.Draw(image)
        self.animator.set_animation(state["animation"])
        self.animator.draw(draw)
        draw.text((6, 5), f"BAUGSYBUDDY  {state['mood'].upper()}", fill=0)
        draw.text((215, 5), datetime.now().strftime("%H:%M"), fill=0)
        for index, (label, key) in enumerate((("F", "hunger"), ("E", "energy"), ("H", "happiness"))):
            x = 8 + index * 80
            value = max(0, min(100, state["stats"][key]))
            draw.text((x, 106), label, fill=0)
            draw.rectangle((x + 12, 107, x + 72, 115), outline=0)
            width = int(58 * value / 100)
            if width:
                draw.rectangle((x + 13, 108, x + 12 + width, 114), fill=0)
        return image

    def display_frame(self, image):
        buffer = self.epd.getbuffer(image)
        if self.refreshes % FULL_REFRESH_EVERY == 0:
            self.epd.displayPartBaseImage(buffer)
        else:
            self.epd.displayPartial(buffer)
        self.refreshes += 1

    def run(self):
        try:
            while True:
                try:
                    state = self.fetch_pet_state()
                except (requests.RequestException, ValueError) as error:
                    LOG.warning("Cannot get pet state; retrying: %s", error)
                else:
                    self.display_frame(self.render_frame(state))
                time.sleep(REFRESH_SECONDS)
        finally:
            self.epd.sleep()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", metavar="PNG", help="save a sample frame without display hardware")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    if args.preview:
        from pet_state import PetMoodEngine
        DisplayController().render_frame(PetMoodEngine().get_state()).save(args.preview)
        print(f"Saved preview to {args.preview}")
        return
    try:
        from waveshare_epd import epd2in13_V4
    except ImportError as error:
        raise SystemExit(f"Display driver or dependency missing: {error}. See README setup.") from error
    epd = epd2in13_V4.EPD()
    if epd.init() != 0:
        raise SystemExit("Display initialization failed. Check SPI and wiring.")
    try:
        DisplayController(epd).run()
    except KeyboardInterrupt:
        print("Display stopped.")


if __name__ == "__main__":
    main()
