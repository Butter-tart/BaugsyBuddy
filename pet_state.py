"""Time-based pet care and mood."""
import time
from dataclasses import asdict, dataclass
from enum import Enum


class Mood(Enum):
    HAPPY = "happy"
    CONTENT = "content"
    NEUTRAL = "neutral"
    GRUMPY = "grumpy"


@dataclass
class PetStats:
    # Hunger is fullness: 100 means well fed.
    hunger: float = 100.0
    energy: float = 100.0
    happiness: float = 100.0
    last_fed: float = 0.0
    last_petted: float = 0.0
    last_played: float = 0.0
    total_playtime: int = 0
    total_pets: int = 0
    created_at: float = 0.0
    last_interaction: float = 0.0
    updated_at: float = 0.0


class PetMoodEngine:
    def __init__(self, saved=None):
        now = time.time()
        self.stats = PetStats(
            last_fed=now, last_petted=now, last_played=now,
            created_at=now, last_interaction=now, updated_at=now,
        )
        if saved is not None:
            values = saved["stats"]
            for name in self.stats.__dataclass_fields__:
                if name in values:
                    setattr(self.stats, name, values[name])
            if "last_interaction" not in values:
                self.stats.last_interaction = max(
                    self.stats.last_fed, self.stats.last_petted, self.stats.last_played
                )
            if "updated_at" not in values:
                self.stats.updated_at = saved.get("timestamp", self.stats.last_interaction)
        self.reaction = None
        self.reaction_until = 0.0
        self.current_mood = Mood.HAPPY

    def update(self):
        now = time.time()
        hours = max(0, now - self.stats.updated_at) / 3600
        self.stats.hunger = max(0, self.stats.hunger - 4 * hours)
        self.stats.happiness = max(0, self.stats.happiness - 3 * hours)
        self.stats.energy = min(100, self.stats.energy + 5 * hours)
        self.stats.updated_at = max(now, self.stats.updated_at)
        self._calculate_mood(now)

    def _calculate_mood(self, now):
        hours = max(0, now - self.stats.last_interaction) / 3600
        average = (self.stats.hunger + self.stats.energy + self.stats.happiness) / 3
        if hours >= 24 or average < 30:
            self.current_mood = Mood.GRUMPY
        elif hours >= 8 or average < 55:
            self.current_mood = Mood.NEUTRAL
        elif hours >= 2 or average < 80:
            self.current_mood = Mood.CONTENT
        else:
            self.current_mood = Mood.HAPPY

    def _care(self, animation):
        self.stats.last_interaction = time.time()
        self.reaction = animation
        self.reaction_until = self.stats.last_interaction + 30
        self._calculate_mood(self.stats.last_interaction)

    def feed(self):
        self.update()
        self.stats.hunger = min(100, self.stats.hunger + 30)
        self.stats.last_fed = time.time()
        self._care("eating")
        return "Nom nom!"

    def pet(self):
        self.update()
        self.stats.happiness = min(100, self.stats.happiness + 20)
        self.stats.last_petted = time.time()
        self.stats.total_pets += 1
        self._care("happy")
        return "Purr!"

    def play(self):
        self.update()
        self.stats.energy = max(0, self.stats.energy - 15)
        self.stats.happiness = min(100, self.stats.happiness + 25)
        self.stats.last_played = time.time()
        self.stats.total_playtime += 1
        self._care("bouncing")
        return "Let's play!"

    def sleep(self):
        self.update()
        self.stats.energy = 100
        self._care("sleeping")
        return "Zzz..."

    def get_state(self):
        self.update()
        now = time.time()
        return {
            "mood": self.current_mood.value,
            "stats": asdict(self.stats),
            "last_interaction_minutes": max(0, now - self.stats.last_interaction) / 60,
            "timestamp": now,
            "animation": self.get_animation_state(),
        }

    def get_animation_state(self):
        if time.time() < self.reaction_until:
            return self.reaction
        if self.stats.energy < 20:
            return "sleeping"
        return {
            Mood.HAPPY: "bouncing",
            Mood.CONTENT: "idle",
            Mood.NEUTRAL: "idle",
            Mood.GRUMPY: "annoyed",
        }[self.current_mood]
