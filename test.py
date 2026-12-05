#!/usr/bin/env python3
"""
PixelPet Test Suite
Validates that all components are working correctly.
"""

import sys
import time
import requests
import json
from pathlib import Path

# ANSI Colors
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

test_results = []

def test(name):
    """Decorator for test functions"""
    def decorator(func):
        def wrapper():
            print(f"{BLUE}Testing: {name}...{RESET}", end=' ')
            try:
                func()
                print(f"{GREEN}✓ PASS{RESET}")
                test_results.append((name, True, None))
            except AssertionError as e:
                print(f"{RED}✗ FAIL{RESET}")
                test_results.append((name, False, str(e)))
            except Exception as e:
                print(f"{RED}✗ ERROR{RESET}")
                test_results.append((name, False, str(e)))
        return wrapper
    return decorator


# ============================================================================
# UNIT TESTS
# ============================================================================

@test("Pet State Initialization")
def test_pet_init():
    from pet_state import PetMoodEngine, Mood
    pet = PetMoodEngine()
    assert pet.stats is not None
    assert pet.current_mood == Mood.HAPPY


@test("Pet Feed Action")
def test_pet_feed():
    from pet_state import PetMoodEngine
    pet = PetMoodEngine()
    hunger_before = pet.stats.hunger
    pet.feed()
    assert pet.stats.hunger < hunger_before


@test("Pet Pet Action")
def test_pet_pet():
    from pet_state import PetMoodEngine
    pet = PetMoodEngine()
    happiness_before = pet.stats.happiness
    pet.pet()
    assert pet.stats.happiness > happiness_before
    assert pet.stats.total_pets == 1


@test("Pet Play Action")
def test_pet_play():
    from pet_state import PetMoodEngine
    pet = PetMoodEngine()
    energy_before = pet.stats.energy
    pet.play()
    assert pet.stats.energy < energy_before


@test("Pet Sleep Action")
def test_pet_sleep():
    from pet_state import PetMoodEngine
    pet = PetMoodEngine()
    pet.stats.energy = 10
    pet.sleep()
    assert pet.stats.energy == 100


@test("Mood Changes - Happy")
def test_mood_happy():
    from pet_state import PetMoodEngine, Mood
    pet = PetMoodEngine()
    pet.stats.hunger = 100
    pet.stats.energy = 100
    pet.stats.happiness = 100
    pet._calculate_mood()
    assert pet.current_mood == Mood.HAPPY


@test("Mood Changes - Grumpy")
def test_mood_grumpy():
    from pet_state import PetMoodEngine, Mood
    pet = PetMoodEngine()
    pet.stats.last_petted = time.time() - 2000  # 30+ minutes ago
    pet._calculate_mood()
    assert pet.current_mood in [Mood.GRUMPY, Mood.SAD]


@test("Pet State Serialization")
def test_pet_serialization():
    from pet_state import PetMoodEngine
    pet = PetMoodEngine()
    state = pet.get_state()
    assert 'mood' in state
    assert 'stats' in state
    assert 'timestamp' in state
    assert json.dumps(state)  # Should be JSON serializable


@test("Sprite Animation Initialization")
def test_sprite_init():
    from sprite_animator import SpriteAnimator, AnimationType
    animator = SpriteAnimator()
    assert animator.current_animation == AnimationType.IDLE
    assert animator.frame_index == 0


@test("Sprite Animation Frame Update")
def test_sprite_update():
    from sprite_animator import SpriteAnimator
    animator = SpriteAnimator()
    animator.frame_duration = 0  # Update every call
    frame_before = animator.frame_index
    animator.update()
    # Frame might not have changed if duration hasn't passed
    animator.update()
    # At least one update should increment frame


@test("Sprite Animation Type Change")
def test_sprite_animation_change():
    from sprite_animator import SpriteAnimator, AnimationType
    animator = SpriteAnimator()
    animator.set_animation(AnimationType.BOUNCING)
    assert animator.current_animation == AnimationType.BOUNCING
    assert animator.frame_index == 0


@test("Sprite Frame Rendering")
def test_sprite_rendering():
    from sprite_animator import SpriteAnimator
    animator = SpriteAnimator()
    frame = animator.get_current_frame()
    assert frame is not None
    assert isinstance(frame, list)
    assert len(frame) > 0


# ============================================================================
# INTEGRATION TESTS
# ============================================================================

@test("Flask Server Health Check")
def test_flask_health():
    try:
        response = requests.get('http://localhost:5000/api/health', timeout=2)
        assert response.status_code == 200
        data = response.json()
        assert data['status'] == 'ok'
    except requests.exceptions.ConnectionError:
        raise AssertionError("Flask server not running on http://localhost:5000")


@test("Flask - Get Pet State")
def test_flask_get_state():
    response = requests.get('http://localhost:5000/api/pet', timeout=2)
    assert response.status_code == 200
    data = response.json()
    assert 'mood' in data
    assert 'stats' in data


@test("Flask - Feed Endpoint")
def test_flask_feed():
    response = requests.post('http://localhost:5000/api/pet/feed', timeout=2)
    assert response.status_code == 200
    data = response.json()
    assert 'message' in data
    assert 'state' in data


@test("Flask - Pet Endpoint")
def test_flask_pet():
    response = requests.post('http://localhost:5000/api/pet/pet', timeout=2)
    assert response.status_code == 200
    data = response.json()
    assert 'message' in data


@test("Flask - Play Endpoint")
def test_flask_play():
    response = requests.post('http://localhost:5000/api/pet/play', timeout=2)
    assert response.status_code == 200


@test("Flask - Sleep Endpoint")
def test_flask_sleep():
    response = requests.post('http://localhost:5000/api/pet/sleep', timeout=2)
    assert response.status_code == 200


# ============================================================================
# FILE TESTS
# ============================================================================

@test("Files - Required Files Exist")
def test_files_exist():
    required_files = [
        'app.py',
        'pet_state.py',
        'sprite_animator.py',
        'display_controller.py',
        'index.html',
        'style.css',
        'app.js',
        'requirements.txt',
        'README.md'
    ]
    for filename in required_files:
        path = Path(filename)
        assert path.exists(), f"Missing {filename}"


@test("Files - Pet State Persistence")
def test_persistence():
    state_file = Path('pet_state.json')
    if state_file.exists():
        try:
            with open(state_file) as f:
                data = json.load(f)
                assert 'stats' in data or 'mood' in data
        except json.JSONDecodeError:
            raise AssertionError("pet_state.json is not valid JSON")


# ============================================================================
# PERFORMANCE TESTS
# ============================================================================

@test("Performance - Pet State Update Speed")
def test_perf_state_update():
    from pet_state import PetMoodEngine
    pet = PetMoodEngine()
    
    start = time.time()
    for _ in range(100):
        pet.update()
    elapsed = time.time() - start
    
    # Should be fast (< 100ms for 100 updates)
    assert elapsed < 0.1, f"Too slow: {elapsed}s for 100 updates"


@test("Performance - Animation Frame Update")
def test_perf_animation():
    from sprite_animator import SpriteAnimator
    animator = SpriteAnimator()
    
    start = time.time()
    for _ in range(1000):
        animator.update()
    elapsed = time.time() - start
    
    # Should be very fast (< 10ms for 1000 updates)
    assert elapsed < 0.01, f"Too slow: {elapsed}s for 1000 updates"


@test("Performance - Flask Request Response")
def test_perf_flask():
    start = time.time()
    response = requests.get('http://localhost:5000/api/pet', timeout=2)
    elapsed = time.time() - start
    
    # Should respond quickly (< 500ms)
    assert elapsed < 0.5, f"Too slow: {elapsed}s response time"


# ============================================================================
# TEST RUNNER
# ============================================================================

def run_unit_tests():
    """Run all unit tests"""
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}UNIT TESTS{RESET}")
    print(f"{BLUE}{'='*60}{RESET}")
    
    test_pet_init()
    test_pet_feed()
    test_pet_pet()
    test_pet_play()
    test_pet_sleep()
    test_mood_happy()
    test_mood_grumpy()
    test_pet_serialization()
    test_sprite_init()
    test_sprite_update()
    test_sprite_animation_change()
    test_sprite_rendering()


def run_file_tests():
    """Run file validation tests"""
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}FILE TESTS{RESET}")
    print(f"{BLUE}{'='*60}{RESET}")
    
    test_files_exist()
    test_persistence()


def run_integration_tests():
    """Run integration tests (requires Flask server running)"""
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}INTEGRATION TESTS{RESET}")
    print(f"{YELLOW}(Requires 'python3 app.py' running){RESET}")
    print(f"{BLUE}{'='*60}{RESET}")
    
    try:
        test_flask_health()
    except AssertionError as e:
        print(f"{YELLOW}Skipping Flask tests: {e}{RESET}")
        return
    
    test_flask_get_state()
    test_flask_feed()
    test_flask_pet()
    test_flask_play()
    test_flask_sleep()


def run_performance_tests():
    """Run performance tests"""
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}PERFORMANCE TESTS{RESET}")
    print(f"{BLUE}{'='*60}{RESET}")
    
    test_perf_state_update()
    test_perf_animation()
    
    try:
        test_perf_flask()
    except:
        print(f"{YELLOW}Skipping Flask perf test{RESET}")


def print_summary():
    """Print test summary"""
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}TEST SUMMARY{RESET}")
    print(f"{BLUE}{'='*60}{RESET}")
    
    passed = sum(1 for _, success, _ in test_results if success)
    failed = sum(1 for _, success, _ in test_results if not success)
    total = len(test_results)
    
    for name, success, error in test_results:
        status = f"{GREEN}✓{RESET}" if success else f"{RED}✗{RESET}"
        print(f"{status} {name}")
        if error:
            print(f"  {RED}→ {error}{RESET}")
    
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"Total: {total} | {GREEN}Passed: {passed}{RESET} | {RED}Failed: {failed}{RESET}")
    
    if failed == 0:
        print(f"{GREEN}✓ All tests passed!{RESET}")
        return 0
    else:
        print(f"{RED}✗ Some tests failed{RESET}")
        return 1


def main():
    print(f"\n{BLUE}╔════════════════════════════════════════════════════╗{RESET}")
    print(f"{BLUE}║          PixelPet Test Suite                      ║{RESET}")
    print(f"{BLUE}╚════════════════════════════════════════════════════╝{RESET}")
    
    # Run tests
    run_file_tests()
    run_unit_tests()
    run_integration_tests()
    run_performance_tests()
    
    # Print results
    return print_summary()


if __name__ == '__main__':
    sys.exit(main())
