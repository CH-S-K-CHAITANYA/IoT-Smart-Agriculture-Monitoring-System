# 🛠️ Installation & Setup Guide

## Table of Contents
- [Option 1: Python Simulation (Recommended for Students)](#option-1-python-simulation-recommended-for-students)
- [Option 2: Arduino IDE + Real Hardware](#option-2-arduino-ide--real-hardware)
- [Option 3: Wokwi Online Simulation](#option-3-wokwi-online-simulation)
- [Dashboard Setup](#dashboard-setup)
- [Troubleshooting](#troubleshooting)

---

## Option 1: Python Simulation (Recommended for Students)

This is the **easiest and recommended** approach if you don't have physical IoT hardware.

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- Node.js 18+ and npm (for React dashboard)
- Git (for version control)

### Step 1: Install Python

**Windows:**
1. Download Python from [python.org](https://www.python.org/downloads/)
2. During installation, **CHECK** ✅ "Add Python to PATH"
3. Verify: Open Command Prompt and run:
```bash
python --version
# Expected: Python 3.10.x or higher
```

**Mac:**
```bash
brew install python3
python3 --version
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
python3 --version
```

### Step 2: Clone the Repository

```bash
git clone https://github.com/CH-S-K-CHAITANYA/IoT-Smart-Agriculture-Monitoring-System.git
cd IoT-Smart-Agriculture-Monitoring-System
```

### Step 3: Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
| Package | Purpose |
|---------|---------|
| numpy | Numerical computations |
| pandas | Data manipulation |
| matplotlib | Static chart generation |
| seaborn | Statistical visualization |
| colorama | Colored console output |

### Step 5: Run the Simulation

```bash
python main.py
```

**Expected Output:**
- Console shows 24-hour simulation with sensor readings
- `data/sensor_readings.csv` — All logged data
- `data/sensor_readings.json` — JSON format data
- `outputs/sensor_trends.png` — Trend charts
- `outputs/pump_activity.png` — Pump timeline
- `outputs/alert_distribution.png` — Alert breakdown
- `outputs/sensor_correlation.png` — Correlation heatmap

### Step 6: Install Dashboard Dependencies

```bash
cd dashboard
npm install
```

### Step 7: Launch Dashboard

```bash
npm run dev
```

Open your browser at: **http://localhost:5173**

---

## Option 2: Arduino IDE + Real Hardware

### Hardware Required

| Component | Quantity | Approximate Cost |
|-----------|----------|-----------------|
| Arduino UNO / ESP32 | 1 | ₹500 / ₹600 |
| DHT22 Sensor | 1 | ₹200 |
| Capacitive Soil Moisture Sensor | 1 | ₹150 |
| LDR Module | 1 | ₹50 |
| HC-SR04 Ultrasonic Sensor | 1 | ₹100 |
| 5V Relay Module | 1 | ₹80 |
| Breadboard | 1 | ₹80 |
| Jumper Wires (M-M, M-F) | 20+ | ₹100 |
| USB Cable (Type-A to B) | 1 | ₹100 |
| Small Water Pump (optional) | 1 | ₹150 |
| **Total** | | **~₹1,300** |

### Step 1: Install Arduino IDE

1. Download from [arduino.cc/en/software](https://www.arduino.cc/en/software)
2. Install and open Arduino IDE

### Step 2: Install Required Libraries

In Arduino IDE: **Sketch → Include Library → Manage Libraries**

Search and install:
- **DHT sensor library** by Adafruit
- **Adafruit Unified Sensor** by Adafruit

### Step 3: Connect Hardware

```
Arduino UNO Pin Connections:
─────────────────────────────────────────
  DHT22:
    VCC  → 5V
    GND  → GND
    DATA → Digital Pin 2

  Soil Moisture Sensor:
    VCC  → 5V
    GND  → GND
    AO   → Analog Pin A0

  LDR Module:
    VCC  → 5V
    GND  → GND
    AO   → Analog Pin A1

  HC-SR04 Ultrasonic:
    VCC  → 5V
    GND  → GND
    TRIG → Digital Pin 9
    ECHO → Digital Pin 10

  Relay Module:
    VCC  → 5V
    GND  → GND
    IN   → Digital Pin 7

  Status LED:
    (+)  → Pin 13 (via 220Ω resistor)
    (-)  → GND
─────────────────────────────────────────
```

### Step 4: Upload Code

1. Open `arduino_code/smart_agriculture.ino` in Arduino IDE
2. Select board: **Tools → Board → Arduino UNO** (or ESP32)
3. Select port: **Tools → Port → COM3** (your port)
4. Click **Upload** ⬆️
5. Open Serial Monitor: **Tools → Serial Monitor** (9600 baud)

---

## Option 3: Wokwi Online Simulation

[Wokwi](https://wokwi.com) is a **free online simulator** for Arduino/ESP32 — no hardware needed!

### Steps:

1. Go to [wokwi.com](https://wokwi.com)
2. Click **"New Project"** → Select **"Arduino UNO"**
3. Copy the code from `arduino_code/smart_agriculture.ino` into the editor
4. Add components from the sidebar:
   - DHT22 sensor
   - Potentiometer (simulates soil moisture)
   - Photoresistor (LDR)
   - HC-SR04 ultrasonic sensor
   - LED (pump indicator)
5. Wire components as described in the pin connections above
6. Click **"Start Simulation"** ▶️
7. View output in the Serial Monitor panel

### Using the Wokwi Config File:

Alternatively, you can import the circuit:
1. Create a new Wokwi project
2. Switch to the **diagram.json** tab
3. Replace contents with `arduino_code/wokwi_simulation.json`
4. Paste the Arduino code in the code tab
5. Start simulation

### Tips for Wokwi:
- Use the **potentiometer** knob to simulate different soil moisture levels
- Click the **DHT22** to change temperature/humidity values
- Adjust the **ultrasonic sensor** distance slider for water level
- Watch the **LED** turn ON/OFF based on soil moisture thresholds

---

## Dashboard Setup

### Running Locally

```bash
# Make sure you're in the project directory
cd IoT-Smart-Agriculture-Monitoring-System

# Install Python dependencies (if not already done)
pip install -r requirements.txt

# Generate data first (optional — dashboard has built-in simulation)
python main.py

# Install dashboard dependencies and launch
cd dashboard
npm install
npm run dev
```

Open **http://localhost:5173** in your browser.

### Dashboard Features

| Feature | Description |
|---------|-------------|
| **SVG Gauges** | Custom semi-circular gauge charts with gradient arcs |
| **Trend Charts** | Recharts area/line charts with threshold reference lines |
| **Alert Feed** | Color-coded notifications by severity |
| **Pump Timeline** | Visual ON/OFF bar strip with hover tooltips |
| **KPI Cards** | Glassmorphism cards with animated status badges |
| **Raw Data Table** | Sortable table with conditional cell coloring |
| **4 View Modes** | Dashboard, Trends, Alerts, Raw Data |

---

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| `npm install` fails | Ensure Node.js 18+ is installed: `node --version` |
| Dashboard blank page | Check browser console (F12) for errors |
| `FileNotFoundError: data/sensor_readings.csv` | Run `python main.py` first to generate data |
| `DHT sensor read failed` (Arduino) | Check wiring, ensure pull-up resistor is present |
| Wokwi simulation is slow | Close other browser tabs, use Chrome |
| `python` command not found (Windows) | Reinstall Python with "Add to PATH" checked |
| Dashboard won't open | Try `http://localhost:5173` manually |
| Charts look blank | Ensure `npm install` completed without errors |

### Getting Help

1. Check the [Issues](https://github.com/CH-S-K-CHAITANYA/IoT-Smart-Agriculture-Monitoring-System/issues) page
2. Create a new issue with your error message
3. Include your Python version and OS information

---

*This guide is part of the IoT-Enabled Smart Agriculture Monitoring System project.*
*Author: CH S K CHAITANYA*
