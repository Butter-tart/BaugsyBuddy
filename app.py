"""Flask dashboard and pet API."""
import json
import os
import tempfile
import threading
import time
from pathlib import Path

from flask import Flask, abort, jsonify, send_from_directory

from pet_state import PetMoodEngine

ROOT = Path(__file__).resolve().parent
STATE_FILE = Path(os.environ.get("PIXELPET_STATE_FILE", ROOT / "pet_state.json"))
app = Flask(__name__, static_folder=None)
lock = threading.RLock()

if STATE_FILE.exists():
    with STATE_FILE.open(encoding="utf-8") as file:
        pet = PetMoodEngine(json.load(file))
else:
    pet = PetMoodEngine()


def save_pet_state(state):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=STATE_FILE.parent, delete=False
        ) as file:
            name = file.name
            json.dump(state, file, indent=2)
        os.replace(name, STATE_FILE)
    finally:
        if name and os.path.exists(name):
            os.unlink(name)


if not STATE_FILE.exists():
    save_pet_state(pet.get_state())


@app.get("/")
def dashboard():
    return send_from_directory(ROOT, "index.html")


@app.get("/<filename>")
def dashboard_asset(filename):
    if filename not in ("app.js", "style.css"):
        abort(404)
    return send_from_directory(ROOT, filename)


@app.get("/api/pet")
def get_pet_state():
    with lock:
        return jsonify(pet.get_state())


@app.post("/api/pet/<action>")
def pet_action(action):
    global pet
    if action not in ("feed", "pet", "play", "sleep", "reset"):
        abort(404)
    with lock:
        if action == "reset":
            pet = PetMoodEngine()
            message = "Pet reset!"
        else:
            message = getattr(pet, action)()
        state = pet.get_state()
        save_pet_state(state)
        return jsonify({"message": message, "state": state, "animation": state["animation"]})


@app.get("/api/health")
def health_check():
    return jsonify({"status": "ok", "timestamp": time.time()})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
