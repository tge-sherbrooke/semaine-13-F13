"""
Fixtures mock pour le mini examen F13.
Simule SPI, GPIO et MQTT sans materiel physique.
NE PAS MODIFIER.
"""

import pytest
import sys
from unittest.mock import MagicMock


@pytest.fixture(autouse=True)
def mock_all_hardware(monkeypatch):
    """Mock SPI, GPIO, and MQTT for CI/CD execution."""

    # Mock spidev
    mock_spidev = MagicMock()
    mock_spidev.SpiDev.return_value.readbytes.return_value = [0x03, 0x20]  # 25.0C
    monkeypatch.setitem(sys.modules, 'spidev', mock_spidev)

    # Mock RPi.GPIO
    mock_gpio = MagicMock()
    mock_gpio.BCM = 11
    mock_gpio.OUT = 0
    mock_pwm_instance = MagicMock()
    mock_gpio.PWM.return_value = mock_pwm_instance
    monkeypatch.setitem(sys.modules, 'RPi', MagicMock())
    monkeypatch.setitem(sys.modules, 'RPi.GPIO', mock_gpio)

    # Mock paho.mqtt
    mock_mqtt = MagicMock()
    mock_client_instance = MagicMock()
    mock_mqtt.Client.return_value = mock_client_instance
    monkeypatch.setitem(sys.modules, 'paho', MagicMock())
    monkeypatch.setitem(sys.modules, 'paho.mqtt', MagicMock())
    monkeypatch.setitem(sys.modules, 'paho.mqtt.client', mock_mqtt)

    return {
        'spidev': mock_spidev,
        'gpio': mock_gpio,
        'mqtt': mock_mqtt,
        'pwm': mock_pwm_instance,
        'mqtt_client': mock_client_instance,
    }


@pytest.fixture
def mock_time(monkeypatch):
    """Mock time.sleep for faster tests."""
    monkeypatch.setattr('time.sleep', lambda s: None)
