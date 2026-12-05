"""
E-ink display controller for Waveshare V4 2.13" display on Raspberry Pi.
Handles rendering sprites, stats, and mood indicators to the display.
"""
import time
import requests
import threading
from PIL import Image, ImageDraw, ImageFont
from sprite_animator import SpriteAnimator, AnimationType


class DisplayController:
    """Controls the e-ink display and animations"""

    # Waveshare V4 2.13" resolution
    DISPLAY_WIDTH = 250
    DISPLAY_HEIGHT = 122

    def __init__(self, api_url="http://localhost:5000", refresh_rate=2):
        """
        Initialize display controller.
        
        Args:
            api_url: Backend Flask API URL
            refresh_rate: Display refresh rate in Hz (1-5 recommended)
        """
        self.api_url = api_url
        self.refresh_interval = 1.0 / refresh_rate
        self.animator = SpriteAnimator()
        self.pet_state = None
        self.running = False
        self.thread = None

        # Try to import waveshare display library
        try:
            from waveshare_epd import epd2in13_V4
            self.epd = epd2in13_V4.EPD()
            self.epd.init()
            self.has_display = True
            print("✓ Waveshare display initialized")
        except ImportError:
            self.epd = None
            self.has_display = False
            print("⚠ Waveshare display not available (OK for testing)")

    def fetch_pet_state(self):
        """Fetch pet state from backend API"""
        try:
            response = requests.get(f"{self.api_url}/api/pet", timeout=2)
            if response.status_code == 200:
                self.pet_state = response.json()
                return True
        except Exception as e:
            print(f"Error fetching pet state: {e}")
        return False

    def render_frame(self):
        """Render current frame to PIL image"""
        # Create white background
        image = Image.new('1', (self.DISPLAY_WIDTH, self.DISPLAY_HEIGHT), 1)
        draw = ImageDraw.Draw(image)

        # Update animator state
        self.animator.update()
        if self.pet_state:
            self.animator.set_animation(self.pet_state.get('animation', 'idle'))

        # Draw pet sprite (ASCII to pixels)
        self._draw_sprite(draw)

        # Draw stats bar
        self._draw_stats_bar(draw)

        # Draw mood indicator
        self._draw_mood_indicator(draw)

        # Draw current time
        self._draw_time(draw)

        return image

    def _draw_sprite(self, draw):
        """Draw sprite ASCII art in center of display"""
        frame = self.animator.get_current_frame()
        if not frame:
            return

        # Center sprite horizontally, upper half of display
        sprite_width = len(frame[0])
        start_x = (self.DISPLAY_WIDTH - sprite_width * 2) // 2
        start_y = 10

        # Draw sprite (each character is 2x2 pixels)
        for row_idx, row in enumerate(frame):
            for col_idx, char in enumerate(row):
                if char == 'X':  # Draw filled pixel
                    x = start_x + col_idx * 2
                    y = start_y + row_idx * 2
                    draw.rectangle([x, y, x+1, y+1], fill=0)
                elif char in 'OO':  # Eyes
                    x = start_x + col_idx * 2
                    y = start_y + row_idx * 2
                    draw.ellipse([x, y, x+1, y+1], fill=0)

    def _draw_stats_bar(self, draw):
        """Draw stats indicators at bottom"""
        if not self.pet_state:
            return

        stats = self.pet_state.get('stats', {})
        bar_height = 10
        bar_start_y = self.DISPLAY_HEIGHT - bar_height - 5

        # Hunger bar (red area)
        hunger = stats.get('hunger', 100) / 100
        draw.rectangle([5, bar_start_y, 5 + int(50 * hunger), bar_start_y + 3], fill=0)

        # Energy bar (green area)
        energy = stats.get('energy', 100) / 100
        draw.rectangle([60, bar_start_y, 60 + int(50 * energy), bar_start_y + 3], fill=0)

        # Happiness bar (blue area)
        happiness = stats.get('happiness', 100) / 100
        draw.rectangle([115, bar_start_y, 115 + int(50 * happiness), bar_start_y + 3], fill=0)

    def _draw_mood_indicator(self, draw):
        """Draw mood emoji and indicator"""
        if not self.pet_state:
            return

        mood = self.pet_state.get('mood', 'neutral')
        mood_emojis = {
            'happy': '😄',
            'content': '😊',
            'neutral': '😐',
            'grumpy': '😠',
            'sad': '😢'
        }

        # Draw mood text at top
        mood_text = mood_emojis.get(mood, '?')
        try:
            # Try to use a small font
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 8)
        except:
            font = ImageFont.load_default()

        draw.text((5, 5), f"Mood: {mood}", font=font, fill=0)

    def _draw_time(self, draw):
        """Draw current time at top right"""
        import datetime
        time_str = datetime.datetime.now().strftime("%H:%M")
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 8)
        except:
            font = ImageFont.load_default()

        draw.text((self.DISPLAY_WIDTH - 35, 5), time_str, font=font, fill=0)

    def display_frame(self, image):
        """Send frame to e-ink display"""
        if not self.has_display:
            # For testing, just show that we would render
            print(f"[Display] Frame rendered: {self.DISPLAY_WIDTH}x{self.DISPLAY_HEIGHT}")
            return

        try:
            # Convert to 1-bit and send to display
            self.epd.display(self.epd.getbuffer(image))
        except Exception as e:
            print(f"Error displaying frame: {e}")

    def run(self):
        """Main loop - fetch state and render frames"""
        self.running = True
        frame_count = 0

        while self.running:
            try:
                # Fetch pet state from API
                if frame_count % 10 == 0:  # Update state every 10 frames
                    self.fetch_pet_state()

                # Render and display frame
                image = self.render_frame()
                self.display_frame(image)

                frame_count += 1
                time.sleep(self.refresh_interval)

            except KeyboardInterrupt:
                self.stop()
            except Exception as e:
                print(f"Error in display loop: {e}")
                time.sleep(1)

    def run_async(self):
        """Start display loop in background thread"""
        if self.thread and self.thread.is_alive():
            return

        self.thread = threading.Thread(target=self.run, daemon=True)
        self.thread.start()
        print("✓ Display controller started (background)")

    def stop(self):
        """Stop the display loop and clean up"""
        self.running = False
        if self.thread:
            self.thread.join(timeout=2)

        if self.has_display and self.epd:
            try:
                self.epd.sleep()
                print("✓ Display put to sleep")
            except Exception as e:
                print(f"Error sleeping display: {e}")


if __name__ == "__main__":
    # Test the display controller
    print("Starting PixelPet Display Controller...")
    controller = DisplayController(refresh_rate=2)
    controller.run_async()

    # Keep running
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down...")
        controller.stop()
