"""
Sprite animator for PixelPet.
Manages frame-based animations and rendering.
"""
from enum import Enum
import time


class AnimationType(Enum):
    IDLE = "idle"
    BOUNCING = "bouncing"
    EATING = "eating"
    SLEEPING = "sleeping"
    ANNOYED = "annoyed"
    SAD = "sad"
    HAPPY = "happy"


class SpriteAnimator:
    """Handles sprite animation frames and state"""

    # Animation frame definitions (simple 8x8 pixel art patterns)
    # Each sprite is a tuple of frame data
    SPRITES = {
        AnimationType.IDLE: [
            # Frame 1 - normal stance
            [
                "  XX  ",
                " XXXX ",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
            # Frame 2 - slight blink
            [
                "  XX  ",
                " X  X ",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
        ],
        AnimationType.BOUNCING: [
            # Bounce frame 1 - top
            [
                "      ",
                "  XX  ",
                " XXXX ",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                "  XX  ",
                "      ",
            ],
            # Bounce frame 2 - middle
            [
                "  XX  ",
                " XXXX ",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
            # Bounce frame 3 - bottom
            [
                "  XX  ",
                " XXXX ",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                "  XX  ",
                "      ",
                "      ",
            ],
        ],
        AnimationType.EATING: [
            # Eating frame 1
            [
                "  XX  ",
                " XXXX ",
                "XXXXXX",
                "XXOOXX",
                "XXXXXX",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
            # Eating frame 2
            [
                "  XX  ",
                " XXXX ",
                "XXXXXX",
                "XXOOXX",
                "XXXXXX",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
        ],
        AnimationType.SLEEPING: [
            # Sleeping frame 1 - eyes closed
            [
                "  XX  ",
                " XXXX ",
                "X--X--",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
            # Sleeping frame 2 - Zzzz
            [
                "  XX  ",
                " XXXX ",
                "X--X--",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
        ],
        AnimationType.ANNOYED: [
            # Annoyed frame 1 - angry eyes
            [
                "  XX  ",
                " XXXX ",
                "X^^X^^",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
            # Annoyed frame 2
            [
                "  XX  ",
                " X  X ",
                "X^^X^^",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
        ],
        AnimationType.SAD: [
            # Sad frame
            [
                "  XX  ",
                " XXXX ",
                "X''X''",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
        ],
        AnimationType.HAPPY: [
            # Happy bounce 1
            [
                "      ",
                "  XX  ",
                " XXXX ",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                "  XX  ",
                "      ",
            ],
            # Happy bounce 2
            [
                "  XX  ",
                " XXXX ",
                "XXXXXX",
                "XXXXXX",
                " XXXX ",
                " XXXX ",
                "  XX  ",
                "  XX  ",
            ],
        ],
    }

    def __init__(self):
        self.current_animation = AnimationType.IDLE
        self.frame_index = 0
        self.frame_time = 0
        self.frame_duration = 0.5  # Seconds per frame
        self.last_frame_time = time.time()

    def set_animation(self, animation_type):
        """Change to a new animation"""
        if isinstance(animation_type, str):
            try:
                animation_type = AnimationType[animation_type.upper()]
            except KeyError:
                animation_type = AnimationType.IDLE

        if animation_type != self.current_animation:
            self.current_animation = animation_type
            self.frame_index = 0
            self.last_frame_time = time.time()

    def update(self):
        """Update animation frame based on elapsed time"""
        now = time.time()
        elapsed = now - self.last_frame_time

        if elapsed >= self.frame_duration:
            frames = self.SPRITES.get(self.current_animation, [])
            if frames:
                self.frame_index = (self.frame_index + 1) % len(frames)
            self.last_frame_time = now

    def get_current_frame(self):
        """Get current animation frame data"""
        frames = self.SPRITES.get(self.current_animation, [])
        if not frames:
            return None
        return frames[self.frame_index % len(frames)]

    def render_to_pixels(self, width=250, height=122):
        """Render sprite to pixel array for e-ink display"""
        # This would render the ASCII sprite to actual pixels
        # For now, return raw frame data
        frame = self.get_current_frame()
        if not frame:
            return None
        return {
            "animation": self.current_animation.value,
            "frame": self.frame_index,
            "data": frame
        }
