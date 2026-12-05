import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pet_state import Mood, PetMoodEngine
from display_controller import DisplayController, FULL_REFRESH_EVERY
from sprite_animator import SpriteAnimator


class PetTests(unittest.TestCase):
    def test_stats_depend_on_elapsed_time_not_polling(self):
        with patch("pet_state.time.time", return_value=100000) as clock:
            pet = PetMoodEngine()
            clock.return_value += 6 * 3600
            first = pet.get_state()["stats"]
            second = pet.get_state()["stats"]
            self.assertEqual(first, second)
            self.assertEqual(first["hunger"], 76)
            self.assertEqual(first["happiness"], 82)

    def test_care_recovery_and_neglect(self):
        with patch("pet_state.time.time", return_value=100000) as clock:
            pet = PetMoodEngine()
            clock.return_value += 25 * 3600
            state = pet.get_state()
            self.assertEqual(state["mood"], Mood.GRUMPY.value)
            before = state["stats"]["hunger"]
            pet.feed()
            after = pet.get_state()
            self.assertGreater(after["stats"]["hunger"], before)
            self.assertEqual(after["animation"], "eating")
            clock.return_value += 31
            self.assertNotEqual(pet.get_state()["animation"], "eating")
            pet.pet()
            self.assertEqual(pet.get_state()["stats"]["total_pets"], 1)

    def test_restore_legacy_state_and_rest_counts_as_care(self):
        with patch("pet_state.time.time", return_value=100000) as clock:
            original = PetMoodEngine().get_state()
            original["stats"].pop("last_interaction")
            original["stats"].pop("updated_at")
            clock.return_value += 25 * 3600
            restored = PetMoodEngine(original)
            self.assertEqual(restored.get_state()["mood"], "grumpy")
            restored.sleep()
            self.assertEqual(restored.get_state()["stats"]["energy"], 100)
            self.assertEqual(restored.get_state()["animation"], "sleeping")
            self.assertEqual(restored.get_state()["last_interaction_minutes"], 0)


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        env = patch.dict("os.environ", {"PIXELPET_STATE_FILE": str(Path(self.temp.name) / "initial.json")})
        env.start()
        self.addCleanup(env.stop)
        import app
        self.module = app
        self.old_path = app.STATE_FILE
        self.old_pet = app.pet
        app.STATE_FILE = Path(self.temp.name) / "state.json"
        app.pet = PetMoodEngine()
        app.app.testing = True
        self.client = app.app.test_client()

    def tearDown(self):
        self.module.STATE_FILE = self.old_path
        self.module.pet = self.old_pet
        self.temp.cleanup()

    def test_dashboard_and_assets(self):
        for path in ("/", "/app.js", "/style.css", "/api/pet"):
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200, path)
            response.close()
        self.assertEqual(self.client.get("/pet_state.py").status_code, 404)
        response = self.client.get("/app.js")
        self.assertNotIn(b"http://localhost:5000", response.data)
        response.close()

    def test_actions_persist_and_restore(self):
        for action in ("feed", "pet", "play", "sleep"):
            response = self.client.post("/api/pet/" + action)
            self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.post("/api/pet/wrong").status_code, 404)
        with self.module.STATE_FILE.open(encoding="utf-8") as file:
            saved = json.load(file)
        restored = PetMoodEngine(saved).get_state()
        self.assertEqual(restored["stats"]["total_pets"], 1)
        self.assertEqual(restored["stats"]["total_playtime"], 1)


class DisplayTests(unittest.TestCase):
    def test_frames_and_driver_refresh_sequence(self):
        class FakeDisplay:
            def __init__(self):
                self.calls = []
            def getbuffer(self, image):
                self.calls.append(("buffer", image.size))
                return image
            def displayPartBaseImage(self, image):
                self.calls.append(("full", image.size))
            def displayPartial(self, image):
                self.calls.append(("partial", image.size))
        fake = FakeDisplay()
        controller = DisplayController(fake)
        state = PetMoodEngine().get_state()
        image = controller.render_frame(state)
        self.assertEqual(image.size, (250, 122))
        self.assertEqual(image.mode, "1")
        for _ in range(FULL_REFRESH_EVERY + 1):
            controller.display_frame(image)
        kinds = [name for name, _ in fake.calls if name != "buffer"]
        self.assertEqual(kinds, ["full"] + ["partial"] * (FULL_REFRESH_EVERY - 1) + ["full"])

    def test_mood_and_animation_change_pixels(self):
        controller = DisplayController()
        state = PetMoodEngine().get_state()
        happy = controller.render_frame(state)
        state["animation"] = "annoyed"
        state["mood"] = "grumpy"
        grumpy = controller.render_frame(state)
        self.assertNotEqual(happy.tobytes(), grumpy.tobytes())

    def test_ascii_frames_show_expressions_and_motion(self):
        animator = SpriteAnimator()
        animator.set_animation("annoyed")
        lines, _ = animator.frame(animator.started_at)
        self.assertIn(">.<", lines[1])
        first = lines[-1]
        lines, _ = animator.frame(animator.started_at + animator.frame_duration)
        self.assertNotEqual(lines[-1], first)
        animator.set_animation("sleeping")
        self.assertIn("-.-", animator.frame(animator.started_at)[0][1])


if __name__ == "__main__":
    unittest.main()
