"""
Milestone 3: Controle PWM + Integration (40 points)
=====================================================

This milestone verifies that the student has:
1. Set up GPIO correctly (setmode, setup/PWM)
2. Configured LED PWM at high frequency (>=1000 Hz)
3. Configured servo PWM at 50 Hz
4. Implemented servo angle-to-duty-cycle conversion (2.5 + angle/18)
5. Implemented graceful shutdown (GPIO.cleanup + KeyboardInterrupt/finally)

These tests analyze code structure (AST/regex).
No student code is imported or executed.
"""

import re
from pathlib import Path

import pytest


# ---------------------------------------------------------------------------
# Helper: Get repository root
# ---------------------------------------------------------------------------
def get_repo_root():
    """Find the repository root by looking for .github folder."""
    current = Path(__file__).parent.parent
    if (current / ".github").exists():
        return current
    return current


REPO_ROOT = get_repo_root()


# ---------------------------------------------------------------------------
# Helper: Strip comments to avoid matching TODO hints
# ---------------------------------------------------------------------------
def strip_comments(source: str) -> str:
    """Remove comment lines and inline comments to avoid matching TODO hints."""
    lines = source.split('\n')
    stripped = []
    for line in lines:
        # Skip full-line comments (including TODO hints)
        stripped_line = line.lstrip()
        if stripped_line.startswith('#'):
            continue
        # Remove inline comments (but not inside strings)
        # Simple approach: only strip if # is preceded by whitespace
        if '  #' in line:
            line = line[:line.index('  #')]
        stripped.append(line)
    return '\n'.join(stripped)


# ---------------------------------------------------------------------------
# Test 3.1: GPIO Setup (8 points)
# ---------------------------------------------------------------------------
def test_gpio_setup():
    """
    Verify that GPIO is configured correctly.

    Expected: GPIO.setmode AND (GPIO.setup or GPIO.PWM) patterns

    Suggestion: Configure GPIO:
        import RPi.GPIO as GPIO
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(17, GPIO.OUT)
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    has_setmode = bool(re.search(r'GPIO\.setmode\s*\(', content))
    has_setup = bool(re.search(r'GPIO\.setup\s*\(', content))
    has_pwm = bool(re.search(r'GPIO\.PWM\s*\(', content))

    assert has_setmode and (has_setup or has_pwm), (
        f"\n\n"
        f"Expected: GPIO.setmode() AND GPIO.setup() or GPIO.PWM()\n"
        f"Actual: setmode={'found' if has_setmode else 'MISSING'}, "
        f"setup={'found' if has_setup else 'MISSING'}, "
        f"PWM={'found' if has_pwm else 'MISSING'}\n\n"
        f"Suggestion: Configure GPIO:\n"
        f"  import RPi.GPIO as GPIO\n"
        f"  GPIO.setmode(GPIO.BCM)\n"
        f"  GPIO.setup(17, GPIO.OUT)  # LED\n"
        f"  GPIO.setup(18, GPIO.OUT)  # Servo\n"
    )


# ---------------------------------------------------------------------------
# Test 3.2: LED PWM Configuration (8 points)
# ---------------------------------------------------------------------------
def test_led_pwm_config():
    """
    Verify that LED PWM uses high frequency (>=1000 Hz).

    Expected: GPIO.PWM with frequency >= 1000

    WHY THIS MATTERS:
    LEDs need high PWM frequency (>=1000 Hz) to avoid visible flickering.

    Suggestion: Configure LED PWM:
        led_pwm = GPIO.PWM(17, 1000)  # 1000 Hz
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    # Look for PWM with frequency >= 1000
    has_high_freq = bool(re.search(r'PWM\s*\(\s*\d+\s*,\s*(\d{4,})', content))

    assert has_high_freq, (
        f"\n\n"
        f"Expected: LED PWM with frequency >= 1000 Hz\n"
        f"Actual: No GPIO.PWM(pin, freq>=1000) found\n\n"
        f"WHY THIS MATTERS:\n"
        f"  LEDs need high PWM frequency to avoid visible flickering.\n"
        f"  1000 Hz is the standard for LED dimming.\n\n"
        f"Suggestion: Configure LED PWM:\n"
        f"  led_pwm = GPIO.PWM(17, 1000)  # 1000 Hz for LED\n"
        f"  led_pwm.start(0)\n"
    )


# ---------------------------------------------------------------------------
# Test 3.3: Servo PWM Configuration (8 points)
# ---------------------------------------------------------------------------
def test_servo_pwm_config():
    """
    Verify that servo PWM uses 50 Hz.

    Expected: GPIO.PWM with 50 Hz frequency

    WHY THIS MATTERS:
    Standard servos expect a 50 Hz PWM signal (20ms period).
    Using wrong frequency will cause erratic behavior.

    Suggestion: Configure servo PWM:
        servo_pwm = GPIO.PWM(18, 50)  # 50 Hz
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    # Look for PWM with 50 Hz
    has_servo_freq = bool(re.search(r'PWM\s*\(\s*\d+\s*,\s*50\s*\)', content))

    assert has_servo_freq, (
        f"\n\n"
        f"Expected: Servo PWM with 50 Hz frequency\n"
        f"Actual: No GPIO.PWM(pin, 50) found\n\n"
        f"WHY THIS MATTERS:\n"
        f"  Standard servos expect a 50 Hz PWM signal (20ms period).\n"
        f"  Using the wrong frequency causes erratic servo movement.\n\n"
        f"Suggestion: Configure servo PWM:\n"
        f"  servo_pwm = GPIO.PWM(18, 50)  # 50 Hz for servo\n"
        f"  servo_pwm.start(0)\n"
    )


# ---------------------------------------------------------------------------
# Test 3.4: Servo Angle Conversion (8 points)
# ---------------------------------------------------------------------------
def test_servo_angle_conversion():
    """
    Verify that servo angle-to-duty-cycle conversion is implemented.

    Expected: 2.5 AND /18 or angle.*18 pattern (duty_cycle = 2.5 + angle/18.0)

    The servo angle formula converts degrees (0-180) to duty cycle (2.5-12.5%):
        duty_cycle = 2.5 + angle / 18.0

    Suggestion: Implement angle conversion:
        def set_servo_angle(angle):
            duty_cycle = 2.5 + angle / 18.0
            servo_pwm.ChangeDutyCycle(duty_cycle)
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    has_base = bool(re.search(r'2\.5', content))
    has_divisor = bool(re.search(r'/\s*18', content)) or bool(re.search(r'angle.*18|18.*angle', content))

    assert has_base and has_divisor, (
        f"\n\n"
        f"Expected: Servo angle conversion formula (2.5 + angle/18)\n"
        f"Actual: 2.5={'found' if has_base else 'MISSING'}, "
        f"/18={'found' if has_divisor else 'MISSING'}\n\n"
        f"Suggestion: Implement servo angle conversion:\n"
        f"  def set_servo_angle(angle):\n"
        f"      duty_cycle = 2.5 + angle / 18.0\n"
        f"      servo_pwm.ChangeDutyCycle(duty_cycle)\n"
        f"      time.sleep(0.5)\n"
        f"      servo_pwm.ChangeDutyCycle(0)  # Eviter le jitter\n"
        f"\n"
        f"The formula maps 0-180 degrees to 2.5-12.5% duty cycle.\n"
    )


# ---------------------------------------------------------------------------
# Test 3.5: Graceful Shutdown (8 points)
# ---------------------------------------------------------------------------
def test_graceful_shutdown():
    """
    Verify that graceful shutdown is implemented.

    Expected: GPIO.cleanup() AND (KeyboardInterrupt OR finally)

    WHY THIS MATTERS:
    Without GPIO.cleanup(), pins remain in their last state after exit.
    This can damage components or cause unexpected behavior on next run.

    Suggestion: Implement graceful shutdown:
        try:
            while True:
                ...
        except KeyboardInterrupt:
            pass
        finally:
            GPIO.cleanup()
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    has_cleanup = bool(re.search(r'GPIO\.cleanup\s*\(', content))
    has_keyboard = bool(re.search(r'KeyboardInterrupt', content))
    has_finally = bool(re.search(r'\bfinally\s*:', content))

    assert has_cleanup and (has_keyboard or has_finally), (
        f"\n\n"
        f"Expected: GPIO.cleanup() with KeyboardInterrupt or finally\n"
        f"Actual: cleanup={'found' if has_cleanup else 'MISSING'}, "
        f"KeyboardInterrupt={'found' if has_keyboard else 'MISSING'}, "
        f"finally={'found' if has_finally else 'MISSING'}\n\n"
        f"WHY THIS MATTERS:\n"
        f"  Without GPIO.cleanup(), pins remain in their last state.\n"
        f"  This can damage components or cause unexpected behavior.\n\n"
        f"Suggestion: Implement graceful shutdown:\n"
        f"  try:\n"
        f"      while True:\n"
        f"          # Main loop\n"
        f"          ...\n"
        f"  except KeyboardInterrupt:\n"
        f"      print('Arret demande')\n"
        f"  finally:\n"
        f"      GPIO.cleanup()\n"
        f"      client.disconnect()\n"
        f"      spi.close()\n"
    )
