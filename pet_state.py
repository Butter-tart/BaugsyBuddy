"""
Pet mood and state management system.
Tracks pet stats and determines mood based on care frequency.
"""
import time
from dataclasses import dataclass, asdict
from enum import Enum
from datetime import datetime, timedelta


class Mood(Enum):
    """Pet mood states"""
    HAPPY = "happy"
    CONTENT = "content"
    NEUTRAL = "neutral"
    GRUMPY = "grumpy"
    SAD = "sad"


@dataclass
class PetStats:
    """Pet statistics and state"""
    hunger: float = 100.0  # 0-100 (100 = full)
    energy: float = 100.0  # 0-100 (100 = well-rested)
    happiness: float = 100.0  # 0-100 (100 = very happy)
    last_fed: float = None  # Unix timestamp
    last_petted: float = None  # Unix timestamp
    last_played: float = None  # Unix timestamp
    total_playtime: int = 0  # Seconds played
    total_pets: int = 0  # Times petted
    created_at: float = None  # Unix timestamp


class PetMoodEngine:
    """Calculates and manages pet mood based on stats"""

    def __init__(self):
        self.stats = PetStats(
            last_fed=time.time(),
            last_petted=time.time(),
            last_played=time.time(),
            created_at=time.time()
        )
        self.current_mood = Mood.HAPPY

    def update(self):
        """Update pet stats based on time passed"""
        now = time.time()

        # Hunger increases over time (every 5 minutes = 10 points)
        minutes_since_fed = (now - self.stats.last_fed) / 60
        hunger_increase = (minutes_since_fed / 5) * 10
        self.stats.hunger = max(0, min(100, 100 - hunger_increase))

        # Energy decreases if played recently, recovers if resting
        minutes_since_played = (now - self.stats.last_played) / 60
        if minutes_since_played < 2:
            self.stats.energy = max(0, self.stats.energy - 2)
        else:
            self.stats.energy = min(100, self.stats.energy + 0.5)

        # Happiness degrades if neglected
        minutes_since_petted = (now - self.stats.last_petted) / 60
        happiness_loss = (minutes_since_petted / 10) * 1
        self.stats.happiness = max(0, 100 - happiness_loss)

        self._calculate_mood()

    def feed(self):
        """Feed the pet"""
        self.stats.hunger = max(0, self.stats.hunger - 30)
        self.stats.last_fed = time.time()
        self._calculate_mood()
        return "Nom nom! 😋"

    def pet(self):
        """Pet the pet"""
        self.stats.last_petted = time.time()
        self.stats.happiness = min(100, self.stats.happiness + 15)
        self.stats.total_pets += 1
        self._calculate_mood()
        return "Purr! 🐱"

    def play(self):
        """Play with the pet"""
        self.stats.last_played = time.time()
        self.stats.energy = max(0, self.stats.energy - 20)
        self.stats.happiness = min(100, self.stats.happiness + 25)
        self.stats.total_playtime += 1
        self._calculate_mood()
        return "Wheee! 🎮"

    def sleep(self):
        """Make the pet sleep"""
        self.stats.energy = 100
        return "Zzzzz 😴"

    def _calculate_mood(self):
        """Determine mood based on current stats"""
        avg_stat = (
            self.stats.hunger / 100 +
            self.stats.energy / 100 +
            self.stats.happiness / 100
        ) / 3

        minutes_since_interaction = (
            time.time() - max(
                self.stats.last_fed,
                self.stats.last_petted,
                self.stats.last_played
            )
        ) / 60

        # Mood decisions
        if avg_stat > 0.8 and minutes_since_interaction < 5:
            self.current_mood = Mood.HAPPY
        elif avg_stat > 0.6 and minutes_since_interaction < 15:
            self.current_mood = Mood.CONTENT
        elif avg_stat > 0.4 and minutes_since_interaction < 30:
            self.current_mood = Mood.NEUTRAL
        elif avg_stat > 0.2 or minutes_since_interaction < 60:
            self.current_mood = Mood.GRUMPY
        else:
            self.current_mood = Mood.SAD

    def get_state(self):
        """Get current pet state as dictionary"""
        self.update()
        return {
            "mood": self.current_mood.value,
            "stats": asdict(self.stats),
            "last_interaction_minutes": (
                time.time() - max(
                    self.stats.last_fed,
                    self.stats.last_petted,
                    self.stats.last_played
                )
            ) / 60,
            "timestamp": time.time()
        }

    def get_animation_state(self):
        """Get animation hint based on mood and stats"""
        if self.stats.energy < 20:
            return "sleeping"
        elif self.current_mood == Mood.HAPPY:
            return "bouncing"
        elif self.current_mood == Mood.CONTENT:
            return "idle"
        elif self.current_mood == Mood.GRUMPY:
            return "annoyed"
        else:
            return "sad"
