# F13 -- Mini examen pratique: Systeme de controle de temperature

**Cours** : 243-413-SH -- Introduction aux objets connectes
**Semaine** : 13
**Type** : Formatif (non note)
**Retries** : Illimites - poussez autant de fois que necessaire!

---

> **Pratique autonome** -- Ce formatif est une evaluation formative (non notee). Contrairement au laboratoire guide, vous devez completer les taches de maniere autonome. Les tests automatiques vous donnent une retroaction immediate a chaque push.

## Ce que vous avez appris en labo

Ce formatif combine des competences de trois laboratoires :

- **Semaine 10** (SPI et MAX6675) : Configurer le bus SPI (`spidev`), lire et convertir la temperature du thermocouple (resolution 0.25 C, shift >> 3), detecter les erreurs de circuit ouvert (bit 2, masque 0x04)
- **Semaine 5** (MQTT et Adafruit IO) : Configurer un client MQTT avec `paho.mqtt.client`, implementer des callbacks (`on_connect` avec `subscribe`, `on_message` avec `json.loads`), publier des donnees
- **Semaine 12** (PWM -- LED et servo) : LED a 1000 Hz (duty cycle 0-100%), servo a 50 Hz (formule `2.5 + angle / 18.0`, `ChangeDutyCycle(0)` anti-jitter), arret propre avec `GPIO.cleanup()`

Ce formatif vous demande de combiner ces competences dans un systeme de controle de temperature.

---

## Format

Ce formatif **simule le format de l'examen FINAL** : 3 phases, integration progressive, scenario complet.

> **Ce formatif est votre meilleure preparation pour l'examen FINAL.**

---

## Progressive Milestones

Ce formatif utilise des **jalons progressifs** avec retroaction detaillee :

| Jalon | Points | Verification |
|-------|--------|-------------|
| **Milestone 1** | 25 pts | Acquisition SPI : import spidev, lecture temperature, detection erreur thermocouple |
| **Milestone 2** | 35 pts | Communication MQTT : import paho, credentials env vars, on_connect + subscribe, on_message + JSON, publish |
| **Milestone 3** | 40 pts | Controle PWM + integration : GPIO setup, LED 1000Hz, servo 50Hz, conversion angle, arret propre |

**Chaque test echoue vous dit** :
- Ce qui etait attendu
- Ce qui a ete trouve
- Une suggestion pour corriger

---

## Scenario

Vous implementez un **systeme de controle de temperature** :

1. **Phase 1** : Lire la temperature d'un thermocouple MAX6675 via SPI
2. **Phase 2** : Publier les lectures via MQTT et recevoir des commandes
3. **Phase 3** : Controler une LED et un servo via PWM selon les commandes

Les consignes arrivent sous forme JSON : `{"puissance_led": 50, "angle_servo": 90}`

---

## Fichier a completer

**`main.py`** -- Le script contient des TODOs a remplir, phase par phase.

### Execution

```bash
uv run main.py
```

> `uv run` installe automatiquement les dependances du bloc `# /// script`.

### Variables d'environnement

Avant de tester localement :

```bash
export ADAFRUIT_IO_USERNAME='votre_username'
export ADAFRUIT_IO_KEY='aio_xxxxx'
export MQTT_BROKER='io.adafruit.com'
```

---

## Milestone 1 : Acquisition SPI (25 pts)

### Ce qui est verifie

1. `main.py` existe dans le depot
2. La librairie `spidev` est importee
3. L'ouverture du bus SPI est presente (`.open(0`)
4. La conversion de temperature utilise la resolution MAX6675 (`0.25` ou `>> 3`)
5. La detection d'erreur thermocouple est presente (`0x04`)

### Rappels

```python
import spidev

spi = spidev.SpiDev()
spi.open(0, 0)
spi.max_speed_hz = 1000000

raw_bytes = spi.readbytes(2)
raw = (raw_bytes[0] << 8) | raw_bytes[1]

if raw & 0x04:
    print("Erreur: thermocouple deconnecte")
else:
    temperature = (raw >> 3) * 0.25
```

---

## Milestone 2 : Communication MQTT (35 pts)

### Ce qui est verifie

1. La librairie `paho.mqtt` est importee
2. Les identifiants sont configures via variables d'environnement
3. Le callback `on_connect` est defini avec `subscribe`
4. Le callback `on_message` est defini avec `json.loads`
5. La publication MQTT est presente (`.publish(`)

### Rappels

```python
import paho.mqtt.client as mqtt

AIO_USERNAME = os.environ.get('ADAFRUIT_IO_USERNAME')
AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')

def on_connect(client, userdata, flags, reason_code, properties):
    client.subscribe(f"{AIO_USERNAME}/feeds/commandes")

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
```

---

## Milestone 3 : Controle PWM + integration (40 pts)

### Ce qui est verifie

1. La configuration GPIO est presente (`GPIO.setmode`, `GPIO.setup` ou `GPIO.PWM`)
2. La LED utilise un PWM haute frequence (>=1000 Hz)
3. Le servo utilise 50 Hz
4. La conversion angle-duty cycle est correcte (`2.5 + angle/18`)
5. L'arret propre est gere (`GPIO.cleanup()` avec `KeyboardInterrupt` ou `finally`)

### Rappels

```python
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)

# LED sur GPIO17 (1000 Hz)
GPIO.setup(17, GPIO.OUT)
led_pwm = GPIO.PWM(17, 1000)
led_pwm.start(0)

# Servo sur GPIO18 (50 Hz)
GPIO.setup(18, GPIO.OUT)
servo_pwm = GPIO.PWM(18, 50)
servo_pwm.start(0)

def set_servo_angle(angle):
    duty_cycle = 2.5 + angle / 18.0
    servo_pwm.ChangeDutyCycle(duty_cycle)
    time.sleep(0.5)
    servo_pwm.ChangeDutyCycle(0)  # Eviter le jitter
```

---

## Workflow de soumission

```
+-------------------------------------------------------------+
|                    WORKFLOW FORMATIF F13                     |
+-------------------------------------------------------------+
|                                                              |
|  1. Configurer les variables d'environnement                 |
|     +-- export ADAFRUIT_IO_USERNAME='...'                    |
|     +-- export ADAFRUIT_IO_KEY='...'                         |
|                                                              |
|  2. Completer main.py phase par phase                        |
|     +-- Phase 1: SPI (import, lecture, conversion, erreur)   |
|     +-- Phase 2: MQTT (connect, publish, subscribe, parse)   |
|     +-- Phase 3: PWM (LED 1000Hz, servo 50Hz, integration)   |
|                                                              |
|  3. Tester localement                                        |
|     +-- uv run main.py                                       |
|                                                              |
|  4. Pousser vers GitHub (SANS les cles!)                     |
|     +-- git add main.py                                      |
|     +-- git commit -m "feat: systeme controle temperature"    |
|     +-- git push origin main                                 |
|                                                              |
+-------------------------------------------------------------+
```

---

## Validation

Les tests automatiques valident votre code a chaque push.

1. Aller sur votre depot GitHub
2. Cliquer sur l'onglet **Actions**
3. Verifier les resultats des 3 milestones

En cas d'echec, lisez les messages d'erreur : ils indiquent exactement quoi corriger.

> **Note** : Les tests simulent le materiel. Votre code est valide sans Raspberry Pi.

---

## Livrables

- [ ] `main.py` complete avec les 3 phases
- [ ] Phase 1 (SPI) : import spidev, lecture temperature, detection erreur
- [ ] Phase 2 (MQTT) : connexion, publication, abonnement, parsing JSON
- [ ] Phase 3 (PWM) : LED, servo, conversion angle, arret propre
- [ ] **PAS DE CLES API DANS LE CODE!**

---

## Comment les tests valident votre code

Les tests automatiques de ce formatif utilisent l'**analyse statique** (AST et regex) uniquement. Aucun code etudiant n'est execute.

Concretement, les tests verifient :
- **Milestone 1** (25 pts) : `main.py` existe, `spidev` est importe, `.open(0` est present (ouverture SPI), conversion temperature (`0.25` ou `>> 3`), detection erreur thermocouple (`0x04`)
- **Milestone 2** (35 pts) : `paho.mqtt` est importe, identifiants via `os.environ.get`, callback `on_connect` defini avec `.subscribe(`, callback `on_message` defini avec `json.loads(`, publication MQTT `.publish(`
- **Milestone 3** (40 pts) : `GPIO.setmode(` et `GPIO.setup(` ou `GPIO.PWM(`, PWM haute frequence (>=1000 Hz pour LED), PWM 50 Hz pour servo, formule `2.5` + `/18`, arret propre (`GPIO.cleanup()` + `KeyboardInterrupt` ou `finally`)

---

Bonne chance!
