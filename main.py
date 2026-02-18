# /// script
# requires-python = ">=3.9"
# dependencies = ["spidev", "rpi-lgpio", "paho-mqtt", "python-dotenv"]
# ///
"""
F13 - Mini examen pratique: Systeme de controle de temperature
Cours 243-413-SH, Semaine 13

Scenario: Implementez un systeme qui:
1. Lit la temperature via SPI (thermocouple MAX6675)
2. Publie les lectures via MQTT et recoit des commandes
3. Controle une LED (resistance chauffante) et un servo (trappe) via PWM

Ce formatif simule le format de l'examen FINAL.
Completez les TODOs dans chaque phase.
"""

import os
import time
import json
from dotenv import load_dotenv

load_dotenv()

# === PHASE 1: Acquisition SPI (25 pts) ===

# TODO: Importer spidev
# TODO: Creer une instance SPI et configurer:
#   - spi.open(0, 0)           # Bus 0, Device 0
#   - spi.max_speed_hz = 1000000
# TODO: Lire la temperature du MAX6675:
#   - Lire 2 bytes: spi.readbytes(2)
#   - Combiner: (byte0 << 8) | byte1
#   - Verifier le bit d'erreur: raw & 0x04 (thermocouple deconnecte)
#   - Convertir: (raw >> 3) * 0.25  (resolution 0.25 C)


# === PHASE 2: Communication MQTT bidirectionnelle (35 pts) ===

# TODO: Importer paho.mqtt.client
# TODO: Recuperer les identifiants via variables d'environnement:
#   - ADAFRUIT_IO_USERNAME = os.environ.get('ADAFRUIT_IO_USERNAME')
#   - ADAFRUIT_IO_KEY = os.environ.get('ADAFRUIT_IO_KEY')
#   - MQTT_BROKER = os.environ.get('MQTT_BROKER', 'io.adafruit.com')
# TODO: Creer le client MQTT et configurer l'authentification
# TODO: Implementer on_connect:
#   - Afficher un message de connexion
#   - S'abonner au topic de commandes (subscribe)
# TODO: Implementer on_message:
#   - Parser le message JSON (json.loads)
#   - Extraire puissance_led et angle_servo
# TODO: Publier la temperature toutes les 5 secondes


# === PHASE 3: Controle PWM des actionneurs (40 pts) ===

# TODO: Importer RPi.GPIO
# TODO: Configurer GPIO:
#   - GPIO.setmode(GPIO.BCM)
#   - GPIO.setup(17, GPIO.OUT)   # LED
#   - GPIO.setup(18, GPIO.OUT)   # Servo
# TODO: Configurer PWM:
#   - LED:   GPIO.PWM(17, 1000)  # 1000 Hz
#   - Servo: GPIO.PWM(18, 50)    # 50 Hz
# TODO: Fonction pour ajuster la LED:
#   - Duty cycle direct (0-100%)
# TODO: Fonction pour ajuster le servo:
#   - Formule: duty_cycle = 2.5 + angle / 18.0
#   - ChangeDutyCycle(duty_cycle)
#   - ChangeDutyCycle(0) apres positionnement (eviter le jitter)
# TODO: Appliquer les commandes recues via MQTT aux actionneurs


# === INTEGRATION ===

# TODO: Boucle principale:
# 1. Lire temperature SPI
# 2. Publier via MQTT
# 3. Les commandes recues ajustent LED et servo
# 4. Arret propre sur Ctrl+C:
#    - GPIO.cleanup()
#    - client.disconnect()
#    - spi.close()
#    Utilisez try/except KeyboardInterrupt ou finally

if __name__ == '__main__':
    pass  # TODO: Implementer la boucle principale
