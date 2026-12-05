"""ASCII-style cat frames for the monochrome e-paper display."""
import time

GLYPHS = {
    " ": ("00000",) * 7,
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "\\": ("10000", "01000", "01000", "00100", "00010", "00010", "00001"),
    "_": ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    "^": ("00100", "01010", "10001", "00000", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "o": ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    ".": ("00000", "00000", "00000", "00000", "00000", "00110", "00110"),
    "-": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    ">": ("10000", "01000", "00100", "00010", "00100", "01000", "10000"),
    "<": ("00001", "00010", "00100", "01000", "00100", "00010", "00001"),
    "|": ("00100", "00100", "00100", "00100", "00100", "00100", "00100"),
    "~": ("00000", "00000", "01001", "10110", "00000", "00000", "00000"),
    "w": ("00000", "00000", "10001", "10001", "10101", "10101", "01010"),
}

class SpriteAnimator:
    def __init__(self):
        self.animation = "idle"
        self.frame_duration = 10
        self.started_at = time.monotonic()

    def set_animation(self, animation):
        if animation != self.animation:
            self.animation = animation
            self.started_at = time.monotonic()

    def frame(self, now=None):
        if now is None:
            now = time.monotonic()
        frame = int((now - self.started_at) / self.frame_duration) % 4
        faces = {
            "idle": ("o.o", "o.o", "o.o", "-.-"),
            "bouncing": ("^.^", "o.o", "^.^", "o.o"),
            "happy": ("^.^", "^w^", "^.^", "^w^"),
            "eating": ("o.o", "o.o", "^.^", "^.^"),
            "sleeping": ("-.-", "-.-", "-.-", "-.-"),
            "annoyed": (">.<", ">.<", "-.-", ">.<"),
        }
        face = faces.get(self.animation, faces["idle"])[frame]
        mouth = "o" if self.animation == "eating" and frame % 2 else "^"
        tail = "~" if frame % 2 else "_"
        return (
            r"  /\_/\  ",
            f" ( {face} ) ",
            f"  > {mouth} <  ",
            f" /|___|\\{tail}",
        ), frame

    def draw(self, draw, now=None):
        lines, frame = self.frame(now)
        bounce = (0, -2, 0, 2)[frame] if self.animation in ("bouncing", "happy") else 0
        for row, line in enumerate(lines):
            for col, character in enumerate(line):
                for gy, glyph_row in enumerate(GLYPHS[character]):
                    for gx, pixel in enumerate(glyph_row):
                        if pixel == "1":
                            x = 65 + col * 12 + gx * 2
                            y = 24 + row * 18 + gy * 2 + bounce
                            draw.rectangle((x, y, x + 1, y + 1), fill=0)

        if self.animation in ("happy", "bouncing"):
            draw.text((34 if frame % 2 == 0 else 207, 35), "*", fill=0)
        elif self.animation == "eating":
            draw.text((207, 43), "nom", fill=0)
        elif self.animation == "sleeping":
            draw.text((207, 35 - frame * 2), "zZ", fill=0)
        elif self.animation == "annoyed":
            draw.text((207, 37 + frame % 2 * 2), "!", fill=0)
