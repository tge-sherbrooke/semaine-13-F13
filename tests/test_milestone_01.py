"""
Milestone 1: Acquisition SPI (25 points)
=========================================

This milestone verifies that the student has:
1. Created a valid main.py script
2. Imported the spidev library
3. Opened the SPI bus correctly
4. Implemented temperature conversion (MAX6675 resolution)
5. Implemented thermocouple error detection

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
# Test 1.1: Script Exists (5 points)
# ---------------------------------------------------------------------------
def test_script_exists():
    """
    Verify that main.py exists in the repository.

    Expected: main.py file present

    Suggestion: Create main.py with your SPI/MQTT/PWM code.
    """
    script_path = REPO_ROOT / "main.py"

    assert script_path.exists(), (
        f"\n\n"
        f"Expected: main.py file in repository root\n"
        f"Actual: File not found at {script_path}\n\n"
        f"Suggestion: Create main.py with your code for the 3 phases.\n"
    )


# ---------------------------------------------------------------------------
# Test 1.2: Spidev Import (5 points)
# ---------------------------------------------------------------------------
def test_spidev_import():
    """
    Verify that the spidev library is imported.

    Expected: import spidev (or from spidev import ...)

    Suggestion: Add: import spidev
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    has_spidev = bool(re.search(r'^\s*import\s+spidev|^\s*from\s+spidev\s+import', content, re.MULTILINE))

    assert has_spidev, (
        f"\n\n"
        f"Expected: import spidev\n"
        f"Actual: spidev library not imported\n\n"
        f"Suggestion: Add at the top of your script:\n"
        f"  import spidev\n"
        f"\n"
        f"spidev is the library for SPI communication on Raspberry Pi.\n"
    )


# ---------------------------------------------------------------------------
# Test 1.3: SPI Open Pattern (5 points)
# ---------------------------------------------------------------------------
def test_spi_open_pattern():
    """
    Verify that the SPI bus is opened correctly.

    Expected: .open(0 pattern (SPI bus 0 opening)

    Suggestion: Add:
        spi = spidev.SpiDev()
        spi.open(0, 0)
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    has_open = bool(re.search(r'\.open\s*\(\s*0', content))

    assert has_open, (
        f"\n\n"
        f"Expected: SPI bus opening with .open(0, ...)\n"
        f"Actual: No .open(0 pattern found\n\n"
        f"Suggestion: Open SPI bus 0, device 0:\n"
        f"  spi = spidev.SpiDev()\n"
        f"  spi.open(0, 0)\n"
        f"  spi.max_speed_hz = 1000000\n"
    )


# ---------------------------------------------------------------------------
# Test 1.4: Temperature Conversion (5 points)
# ---------------------------------------------------------------------------
def test_temperature_conversion():
    """
    Verify that temperature conversion uses MAX6675 resolution.

    Expected: 0.25 multiplication OR >> 3 bit shift (temperature extraction)

    The MAX6675 returns 12 bits of temperature data shifted left by 3.
    Temperature = (raw >> 3) * 0.25

    Suggestion: Convert raw reading:
        temperature = (raw >> 3) * 0.25
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    has_resolution = bool(re.search(r'0\.25', content))
    has_shift = bool(re.search(r'>>\s*3', content))

    assert has_resolution or has_shift, (
        f"\n\n"
        f"Expected: Temperature conversion with 0.25 resolution or >> 3 bit shift\n"
        f"Actual: 0.25={'found' if has_resolution else 'MISSING'}, "
        f">> 3={'found' if has_shift else 'MISSING'}\n\n"
        f"Suggestion: Convert the raw MAX6675 reading:\n"
        f"  raw = (byte0 << 8) | byte1\n"
        f"  temperature = (raw >> 3) * 0.25\n"
        f"\n"
        f"The MAX6675 has 0.25 C resolution (12 bits, shifted left by 3).\n"
    )


# ---------------------------------------------------------------------------
# Test 1.5: Error Detection (5 points)
# ---------------------------------------------------------------------------
def test_error_detection():
    """
    Verify that thermocouple error detection is implemented.

    Expected: 0x04 or & 4 or & 0x04 pattern (bit 2 check)

    The MAX6675 sets bit 2 when the thermocouple is disconnected.

    Suggestion: Check the error bit:
        if raw & 0x04:
            print("Thermocouple deconnecte!")
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    has_error_hex = bool(re.search(r'0x04', content))
    has_error_dec = bool(re.search(r'&\s*4\b', content))
    has_error_mask = bool(re.search(r'&\s*0x04', content))

    assert has_error_hex or has_error_dec or has_error_mask, (
        f"\n\n"
        f"Expected: Thermocouple error detection (bit 2 check)\n"
        f"Actual: 0x04={'found' if has_error_hex else 'MISSING'}, "
        f"& 4={'found' if has_error_dec else 'MISSING'}, "
        f"& 0x04={'found' if has_error_mask else 'MISSING'}\n\n"
        f"Suggestion: Check the thermocouple error bit:\n"
        f"  if raw & 0x04:\n"
        f"      print('Erreur: thermocouple deconnecte')\n"
        f"\n"
        f"Bit 2 of the MAX6675 reading indicates an open thermocouple.\n"
    )
