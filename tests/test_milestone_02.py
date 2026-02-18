"""
Milestone 2: Communication MQTT (35 points)
=============================================

This milestone verifies that the student has:
1. Imported the paho.mqtt library
2. Configured credentials via environment variables
3. Implemented on_connect callback with subscribe
4. Implemented on_message callback with JSON parsing
5. Implemented MQTT publish pattern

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
# Test 2.1: MQTT Import (7 points)
# ---------------------------------------------------------------------------
def test_mqtt_import():
    """
    Verify that the paho.mqtt library is imported.

    Expected: import paho.mqtt.client (or from paho.mqtt ...)

    Suggestion: Add: import paho.mqtt.client as mqtt
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = script_path.read_text()

    has_mqtt = bool(re.search(r'^\s*import\s+paho\.mqtt|^\s*from\s+paho\.mqtt|^\s*import\s+paho', content, re.MULTILINE))

    assert has_mqtt, (
        f"\n\n"
        f"Expected: import paho.mqtt.client\n"
        f"Actual: paho.mqtt library not imported\n\n"
        f"Suggestion: Add at the top of your script:\n"
        f"  import paho.mqtt.client as mqtt\n"
        f"\n"
        f"paho-mqtt is the MQTT client library for Python.\n"
    )


# ---------------------------------------------------------------------------
# Test 2.2: Environment Variable Credentials (7 points)
# ---------------------------------------------------------------------------
def test_env_credentials():
    """
    Verify that MQTT credentials are configured via environment variables.

    Expected: os.environ.get() or os.getenv() with MQTT/AIO variable names

    Suggestion: Never hardcode API keys! Use:
        AIO_USERNAME = os.environ.get('ADAFRUIT_IO_USERNAME')
        AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    has_environ = bool(re.search(r'os\.environ\.get|os\.getenv', content))

    has_credentials = any([
        "ADAFRUIT_IO_USERNAME" in content,
        "AIO_USERNAME" in content,
        "MQTT_USERNAME" in content,
    ])

    has_key = any([
        "ADAFRUIT_IO_KEY" in content,
        "AIO_KEY" in content,
        "MQTT_KEY" in content,
        "MQTT_PASSWORD" in content,
    ])

    assert has_environ and (has_credentials or has_key), (
        f"\n\n"
        f"Expected: Credentials via environment variables\n"
        f"Actual: environ={'found' if has_environ else 'MISSING'}, "
        f"credentials={'found' if has_credentials else 'MISSING'}, "
        f"key={'found' if has_key else 'MISSING'}\n\n"
        f"Suggestion: Configure credentials safely:\n"
        f"  import os\n"
        f"  AIO_USERNAME = os.environ.get('ADAFRUIT_IO_USERNAME')\n"
        f"  AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')\n"
        f"\n"
        f"Never hardcode API keys in your code!\n"
    )


# ---------------------------------------------------------------------------
# Test 2.3: on_connect Callback with Subscribe (7 points)
# ---------------------------------------------------------------------------
def test_on_connect_callback():
    """
    Verify that on_connect callback is defined and subscribes to a topic.

    Expected: on_connect function definition AND subscribe call

    WHY THIS MATTERS:
    Subscribing in on_connect ensures the subscription survives reconnections.

    Suggestion: Define on_connect with subscribe:
        def on_connect(client, userdata, flags, rc):
            client.subscribe("username/feeds/commandes")
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    has_on_connect = bool(re.search(r'def\s+on_connect\s*\(', content))
    has_subscribe = bool(re.search(r'\.subscribe\s*\(', content))

    assert has_on_connect and has_subscribe, (
        f"\n\n"
        f"Expected: on_connect callback with subscribe\n"
        f"Actual: on_connect={'found' if has_on_connect else 'MISSING'}, "
        f"subscribe={'found' if has_subscribe else 'MISSING'}\n\n"
        f"WHY THIS MATTERS:\n"
        f"  Subscribing inside on_connect ensures that if the connection drops\n"
        f"  and reconnects, the subscription is automatically re-established.\n\n"
        f"Suggestion: Define on_connect with subscribe:\n"
        f"  def on_connect(client, userdata, flags, rc):\n"
        f"      print(f'Connected with result code {{rc}}')\n"
        f"      client.subscribe('username/feeds/commandes')\n"
    )


# ---------------------------------------------------------------------------
# Test 2.4: on_message Callback with JSON Parsing (7 points)
# ---------------------------------------------------------------------------
def test_on_message_callback():
    """
    Verify that on_message callback is defined and parses JSON.

    Expected: on_message function definition AND json.loads call

    Suggestion: Define on_message with JSON parsing:
        def on_message(client, userdata, msg):
            data = json.loads(msg.payload.decode())
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    has_on_message = bool(re.search(r'def\s+on_message\s*\(', content))
    has_json_loads = bool(re.search(r'json\.loads\s*\(', content))

    assert has_on_message and has_json_loads, (
        f"\n\n"
        f"Expected: on_message callback with json.loads\n"
        f"Actual: on_message={'found' if has_on_message else 'MISSING'}, "
        f"json.loads={'found' if has_json_loads else 'MISSING'}\n\n"
        f"Suggestion: Define on_message with JSON parsing:\n"
        f"  def on_message(client, userdata, msg):\n"
        f"      data = json.loads(msg.payload.decode())\n"
        f"      puissance_led = data.get('puissance_led', 0)\n"
        f"      angle_servo = data.get('angle_servo', 0)\n"
    )


# ---------------------------------------------------------------------------
# Test 2.5: Publish Pattern (7 points)
# ---------------------------------------------------------------------------
def test_publish_pattern():
    """
    Verify that MQTT publish is used to send data.

    Expected: .publish( call with topic pattern

    Suggestion: Publish temperature readings:
        client.publish("username/feeds/temperature", payload=str(temp))
    """
    script_path = REPO_ROOT / "main.py"

    if not script_path.exists():
        pytest.skip("main.py not found")

    content = strip_comments(script_path.read_text())

    has_publish = bool(re.search(r'\.publish\s*\(', content))

    assert has_publish, (
        f"\n\n"
        f"Expected: MQTT publish call (.publish(...))\n"
        f"Actual: No .publish() call found\n\n"
        f"Suggestion: Publish temperature readings:\n"
        f"  client.publish(\n"
        f"      f'{{AIO_USERNAME}}/feeds/temperature',\n"
        f"      payload=str(temperature)\n"
        f"  )\n"
        f"\n"
        f"Publish periodically in your main loop.\n"
    )
