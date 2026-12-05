"""Small monochrome pixel-art buddy and its animation frames."""
import time


class SpriteAnimator:
    def __init__(self):
        self.animation = "idle"
        self.frame_duration = 10
        self.started_at = time.monotonic()

    def set_animation(self, animation):
        if animation != self.animation:
            self.animation = animation
            self.started_at = time.monotonic()

    def draw(self, draw, now=None):
        if now is None:
            now = time.monotonic()
        frame = int((now - self.started_at) / self.frame_duration) % 4
        bounce = (0, -3, 0, 2)[frame] if self.animation in ("bouncing", "happy") else (0, 0, 1, 0)[frame]
        x, y, scale = 91, 24 + bounce, 4
        sprite = [
            "  ##      ##  ",
            " #  ######  # ",
            "#            #",
            "#            #",
            "#            #",
            "#            #",
            "#            #",
            " #          # ",
            "  #        #  ",
            "  ##########  ",
            "   ##    ##   ",
        ]
        for row, line in enumerate(sprite):
            for col, pixel in enumerate(line):
                if pixel == "#":
                    draw.rectangle((x + col * scale, y + row * scale,
                                    x + (col + 1) * scale - 1, y + (row + 1) * scale - 1), fill=0)

        if self.animation in ("sleeping",) or (self.animation == "idle" and frame == 3):
            eyes = (" ##    ## ",)
        elif self.animation == "annoyed":
            eyes = ("#      #  ", " ##   ##  ")
        else:
            eyes = (" ##    ## ", " ##    ## ")
        for row, line in enumerate(eyes):
            for col, pixel in enumerate(line):
                if pixel == "#":
                    draw.rectangle((x + (col + 2) * scale, y + (row + 4) * scale,
                                    x + (col + 3) * scale - 1, y + (row + 5) * scale - 1), fill=0)
        mouth_y = y + 7 * scale
        if self.animation == "annoyed":
            draw.line((x + 24, mouth_y + 3, x + 32, mouth_y), fill=0, width=2)
        elif self.animation == "eating" and frame % 2:
            draw.rectangle((x + 26, mouth_y, x + 29, mouth_y + 4), fill=0)
        else:
            draw.line((x + 24, mouth_y, x + 28, mouth_y + 3, x + 32, mouth_y), fill=0, width=2)

        if self.animation in ("happy", "bouncing", "eating"):
            sx = 71 if frame % 2 == 0 else 156
            sy = 32 + (frame % 2) * 8
            draw.line((sx - 4, sy, sx + 4, sy), fill=0, width=2)
            draw.line((sx, sy - 4, sx, sy + 4), fill=0, width=2)
        elif self.animation == "sleeping":
            draw.text((157, 30 - frame * 2), "zZ", fill=0)
        elif self.animation == "annoyed":
            draw.text((157, 30 + frame % 2 * 3), "!", fill=0)
