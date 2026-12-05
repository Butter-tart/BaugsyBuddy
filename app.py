"""
Flask backend API for PixelPet.
Provides endpoints for pet interaction and state management.
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
import time
import json
import os
from pet_state import PetMoodEngine

app = Flask(__name__)
CORS(app)

# Initialize pet
pet = PetMoodEngine()
STATE_FILE = "pet_state.json"

# Load pet state from disk if available
def load_pet_state():
    global pet
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, 'r') as f:
                data = json.load(f)
                # Reconstruct pet state from saved data
                pet.stats.__dict__.update(data.get('stats', {}))
                pet.current_mood_value = data.get('mood', 'happy')
        except Exception as e:
            print(f"Could not load state: {e}")

def save_pet_state():
    """Persist pet state to disk"""
    try:
        with open(STATE_FILE, 'w') as f:
            state = pet.get_state()
            json.dump(state, f, indent=2)
    except Exception as e:
        print(f"Could not save state: {e}")

load_pet_state()


@app.route('/api/pet', methods=['GET'])
def get_pet_state():
    """Get current pet state"""
    state = pet.get_state()
    state['animation'] = pet.get_animation_state()
    return jsonify(state)


@app.route('/api/pet/feed', methods=['POST'])
def feed_pet():
    """Feed the pet"""
    message = pet.feed()
    save_pet_state()
    return jsonify({
        "message": message,
        "state": pet.get_state(),
        "animation": "eating"
    })


@app.route('/api/pet/pet', methods=['POST'])
def pet_pet():
    """Pet the pet"""
    message = pet.pet()
    save_pet_state()
    return jsonify({
        "message": message,
        "state": pet.get_state(),
        "animation": "happy"
    })


@app.route('/api/pet/play', methods=['POST'])
def play_with_pet():
    """Play with the pet"""
    message = pet.play()
    save_pet_state()
    return jsonify({
        "message": message,
        "state": pet.get_state(),
        "animation": "bouncing"
    })


@app.route('/api/pet/sleep', methods=['POST'])
def sleep_pet():
    """Make the pet sleep"""
    message = pet.sleep()
    save_pet_state()
    return jsonify({
        "message": message,
        "state": pet.get_state(),
        "animation": "sleeping"
    })


@app.route('/api/pet/reset', methods=['POST'])
def reset_pet():
    """Reset pet to initial state (dev endpoint)"""
    global pet
    pet = PetMoodEngine()
    save_pet_state()
    return jsonify({
        "message": "Pet reset!",
        "state": pet.get_state()
    })


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "ok", "timestamp": time.time()})


if __name__ == '__main__':
    # Run on 0.0.0.0 to be accessible from other machines
    app.run(host='0.0.0.0', port=5000, debug=True)
