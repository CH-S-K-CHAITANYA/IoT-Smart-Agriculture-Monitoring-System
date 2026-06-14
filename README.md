<div align="center">

<img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/React-18.3-20232A?style=for-the-badge&logo=react&logoColor=61DAFB"/>
<img src="https://img.shields.io/badge/Vite-6.0-B73BFE?style=for-the-badge&logo=vite&logoColor=FFD62E"/>
<img src="https://img.shields.io/badge/ESP32-Arduino-E7352C?style=for-the-badge&logo=espressif&logoColor=white"/>
<img src="https://img.shields.io/badge/Simulation-Digital%20Twin-blue?style=for-the-badge"/>
<img src="https://img.shields.io/badge/IoT-Agritech-00E5A0?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge"/>

<br/><br/>

# 🌾 IoT-Enabled Smart Agriculture Monitoring System

### Enterprise-grade Agritech telemetry platform featuring real-time environmental sensing, automated irrigation control loops, Python-based digital twin simulation, and a premium React dashboard

[![License](https://img.shields.io/badge/License-CC%20BY--NC%204.0-green.svg)](LICENSE)
[![Hardware](https://img.shields.io/badge/Hardware-ESP32%20%7C%20Sensor%20Array-red)]()
[![Backend](https://img.shields.io/badge/Backend-Python%20Simulation%20Engine-blue)]()
[![Frontend](https://img.shields.io/badge/Frontend-React%20%7C%20Recharts-success)]()
[![Analytics](https://img.shields.io/badge/Analytics-Pandas%20%7C%20Matplotlib-orange)]()
[![Status](https://img.shields.io/badge/Status-Production--Style-success)]()

<br/>

</div>

---

## 📌 Table of Contents

- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Core Features](#core-features)
- [Industry Relevance & Business Insights](#industry-relevance--business-insights)
- [System Architecture](#system-architecture)
- [Hardware & Telemetry Schema](#hardware--telemetry-schema)
- [Digital Twin & Processing Engine](#digital-twin--processing-engine)
- [Dashboard Layer](#dashboard-layer)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [Dashboard Overview](#dashboard-overview)
- [Screenshots & Outputs](#screenshots--outputs)
- [Verification Performed](#verification-performed)
- [Learning Outcomes](#learning-outcomes)
- [Future Improvements](#future-improvements)
- [License](#license)

---

<a id="overview"></a>

## 🔍 Overview

The **IoT-Enabled Smart Agriculture Monitoring System** is a comprehensive, end-to-end Agritech solution engineered to continuously monitor farm microclimates and automate irrigation infrastructure. 

By integrating a five-sensor array—measuring temperature, humidity, soil moisture, ambient light, and water tank levels—the system dynamically actuates water pumps based on highly tuned hysteresis control loops. 

The architecture supports dual-mode operation:
1. **Physical Edge Deployment:** Utilizing Arduino/ESP32 microcontrollers for real-world hardware actuation.
2. **Digital Twin Simulation:** A sophisticated Python physics engine that mathematically models diurnal cycles and soil desiccation, allowing for software-centric development and UI testing without physical hardware constraints.

Telemetry is visualized through a premium, glassmorphism-styled **React + Vite** operational dashboard, providing facility managers with real-time analytics, historical trends, and critical environmental alerts.

---

<a id="problem-statement"></a>

## ❗ Problem Statement

Traditional agriculture relies heavily on manual field inspections and timer-based irrigation systems, resulting in profound operational inefficiencies and resource waste.

| Operational Issue | Business & Environmental Impact |
|-------------------|---------------------------------|
| **Water Waste** | Blind, schedule-based irrigation over-waters crops and depletes local reservoirs. |
| **Crop Loss** | Lack of real-time temperature/humidity tracking leads to irreversible heat stress or frost damage. |
| **Labor Inefficiency** | Manual daily inspection of expansive acreage is highly labor-intensive and non-scalable. |
| **Equipment Failure** | Running water pumps dry (due to empty reservoir tanks) destroys expensive hardware. |

**Data-driven smart farming solves these architectural flaws.** By transitioning from reactive, manual schedules to proactive, telemetry-driven event loops, deployed systems typically achieve **30–40% water conservation** while eliminating the need for routine physical field audits.

---

<a id="core-features"></a>

## 🚀 Core Features

### Edge Sensing & Actuation
- **Multi-Sensor Array:** Acquisition of Temperature, Humidity, Soil Moisture, Light Intensity, and Tank Volume.
- **Automated Irrigation:** 5V Relay actuation directly tied to soil desiccation thresholds.

### Simulation & Data Engineering
- **Mathematical Digital Twin:** Python models replicate diurnal temperature variations, exponential soil moisture decay, and Poisson-distributed tank refill events.
- **Hysteresis Control Logic:** Advanced pump regulation to prevent mechanical oscillation/chattering near threshold boundaries.
- **Safety Interlocks:** Hard-coded algorithmic overrides that disable pump actuation if the primary water reservoir falls below 10% capacity.

### Operations Dashboard
- **Real-Time Web UI:** Ultra-fast React 18 application bundled with Vite.
- **Interactive Timeseries:** Recharts-powered area and line graphs for 24-hour historical trend analysis.
- **Event-Driven Alert Feed:** Priority-based notifications (INFO, WARNING, CRITICAL).

### Analytics Pipeline
- **Dual-Format Persistence:** Automated CSV logging for local Pandas analytics and JSON output for API ingestion.
- **Automated Chart Generation:** Python-driven visual reports including correlation heatmaps and alert distributions.

---

<a id="industry-relevance--business-insights"></a>

## 🏭 Industry Relevance & Business Insights

| Deployment Sector | Technical Use Case | Real-World Equivalent |
|-------------------|--------------------|-----------------------|
| **Commercial Greenhouses** | Precision climate control and fertigation. | Priva / Argus Control Systems |
| **Open-Field Agritech** | Mesh-networked soil moisture monitoring. | CropX / John Deere Field Connect |
| **Vertical Farming** | Automated hydroponic nutrient dosing loops. | Bowery Farming OS |
| **Smart Irrigation** | Reservoir monitoring and pump orchestration. | Netafim automated valves |

**ROI Metrics:** IoT monitoring pipelines typically achieve capital expenditure payback within **1-2 growing seasons** through combined savings in water utility costs, labor reduction, and optimized crop yields.

---

<a id="system-architecture"></a>

## 🏗️ System Architecture

```text
┌─────────────────────────────────────────────────────────────────┐
│                    SMART AGRICULTURE SYSTEM                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │   DHT22      │    │ Soil Moisture│    │     LDR      │       │
│  │  Temp + Hum  │    │   Sensor     │    │  Light Sensor│       │
│  └──────┬───────┘    └──────┬───────┘    └──────┬───────┘       │
│         │                   │                   │               │
│  ┌──────┴───────┐    ┌──────┴───────┐           │               │
│  │ Water Level  │    │   Relay      │           │               │
│  │   Sensor     │    │   Module     │           │               │
│  └──────┬───────┘    └──────┬───────┘           │               │
│         │                   │                   │               │
│         ▼                   ▼                   ▼               │
│  ┌──────────────────────────────────────────────────────┐       │
│  │               ESP32 / Arduino UNO                    │       │
│  │      (or Python Digital Twin Simulation Engine)      │       │
│  └──────────────────────────┬───────────────────────────┘       │
│                             │                                   │
│                             ▼                                   │
│  ┌──────────────────────────────────────────────────────┐       │
│  │               Data Processing Engine                 │       │
│  │  • Threshold Comparison    • Alert Generation        │       │
│  │  • Hysteresis Pump Control • CSV / JSON Logging      │       │
│  └──────────────────────────┬───────────────────────────┘       │
│                             │                                   │
│                             ▼                                   │
│  ┌──────────────────────────────────────────────────────┐       │
│  │               React + Vite Dashboard                 │       │
│  │  • Real-time SVG Gauges    • Pump Control Status     │       │
│  │  • Historical Trend Charts • Alert Notifications     │       │
│  └──────────────────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────────────────┘
```

---

<a id="hardware--telemetry-schema"></a>

## 🗄️ Hardware & Telemetry Schema

### Sensor Integration

| Sensor Class | Measurement | Range | Actuation Logic / Simulation Model |
|--------------|-------------|-------|------------------------------------|
| **DHT22** | Temp & Humidity | -40–80°C, 0–100% | *Model:* Sinusoidal diurnal day/night cycle |
| **Capacitive Soil** | Soil Moisture | 0–100% | *Logic:* Triggers irrigation below 30%. *Model:* Exponential decay |
| **LDR** | Light Intensity | 0–1000 lux | *Model:* Half-sine solar radiation pattern |
| **HC-SR04** | Tank Water Level | 0–100% | *Logic:* Triggers safety interlock <10%. *Model:* Linear consumption |
| **5V Relay** | Pump Status | Boolean (0/1) | *Actuation:* Driven by Hysteresis Control Engine |

---

<a id="digital-twin--processing-engine"></a>

## 🧠 Digital Twin & Processing Engine

To enable enterprise software development without hardware dependencies, the Python backend acts as a highly accurate physics simulator (`python_simulation/sensor_simulator.py`).

### Advanced Control Algorithms
- **Hysteresis Loop (`threshold_engine.py`):** Instead of a static threshold (e.g., Turn ON at 30%, OFF at 31%), the engine uses a lower bound to activate (30%) and a higher bound to deactivate (60%). This prevents rapid, destructive relay switching.
- **Safety Interlock:** If the ultrasonic sensor detects the water tank is empty, the software forcibly overrides the soil moisture demand, disabling the pump to prevent motor burnout.

---

<a id="dashboard-layer"></a>

## 📊 Dashboard Layer

The frontend is a dedicated React SPA (Single Page Application) optimized for operational oversight.

- **KPI Matrix:** Glassmorphism metric cards rendering instantaneous sensor telemetry.
- **Timeseries Analytics:** Recharts integration rendering a 24-hour moving window of environmental trends, overlaid with static danger thresholds.
- **Actuation Timeline:** Visual Gantt-style chart tracking historical pump ON/OFF durations.
- **Intelligent Alerting:** Dynamic feed prioritizing environmental anomalies (e.g., "CRITICAL: High Temperature 38°C detected").

---

<a id="project-structure"></a>

## 📁 Project Structure

```text
IoT-Smart-Agriculture-Monitoring-System/
│
├── arduino_code/                   # Physical Edge Firmware
│   ├── smart_agriculture.ino       # C++ Sensor & Relay Logic
│   └── wokwi_simulation.json       # Virtual Circuit Diagram
│
├── python_simulation/              # Digital Twin Engine
│   ├── sensor_simulator.py         # Mathematical Sensor Physics
│   ├── threshold_engine.py         # Hysteresis & Interlock Logic
│   ├── alert_system.py             # Event Classification
│   ├── data_logger.py              # I/O Persistence
│   └── generate_outputs.py         # Pandas/Matplotlib Visualizations
│
├── dashboard/                      # Presentation Layer
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── App.jsx                 # Dashboard Routing
│       ├── components/             # Reusable UI Blocks
│       └── utils/                  # Client-side state hydration
│
├── data/                           # Generated Telemetry Outputs
│   ├── sensor_readings.csv
│   └── sensor_readings.json
│
├── outputs/                        # Automated Analytical Charts
│   ├── sensor_trends.png
│   └── alert_distribution.png
│
├── docs/                           # Technical Writeups
├── main.py                         # Simulator Entry Point
├── requirements.txt
└── README.md
```

---

<a id="installation"></a>

## ⚙️ Installation

### Step 1 — Clone Repository

```powershell
git clone [https://github.com/CH-S-K-CHAITANYA/IoT-Smart-Agriculture-Monitoring-System.git](https://github.com/CH-S-K-CHAITANYA/IoT-Smart-Agriculture-Monitoring-System.git)
cd IoT-Smart-Agriculture-Monitoring-System
```

### Step 2 — Initialize Python Analytics Engine

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3 — Initialize React Dashboard

```powershell
cd dashboard
npm install
cd ..
```

---

<a id="how-to-run"></a>

## ▶️ How to Run

### Execute the Digital Twin Pipeline

To generate the 24-hour synthetic telemetry dataset, process the control logic, and compile analytical charts:

```powershell
python main.py
```
*Expected Output: The script will populate the `data/` folder with CSV/JSON logs and the `outputs/` folder with analytical PNG charts.*

### Launch the Operations Dashboard

```powershell
cd dashboard
npm run dev
```
Navigate to the local Vite port (usually `http://localhost:5173`) to view the interactive web console.

---

<a id="dashboard-overview"></a>

## 🖥️ Dashboard Overview

### Unified Command Console

The React frontend translates raw CSV/JSON telemetry into a cohesive command center. Users can seamlessly toggle between real-time spatial awareness (SVG Gauges) and longitudinal analysis (Area Charts). The conditional rendering logic ensures critical alerts draw immediate operator attention via color-coded visual cues.

---

<a id="screenshots--outputs"></a>

## 🖼️ Screenshots & Outputs

<div align="center">

### Dashboard

<img src="outputs/Dashboard.png" width="90%"/>

<br/><br/>

### Sensor Trends (24-Hour Timeseries)

<img src="outputs/sensor_trends.png" width="90%"/>

<br/><br/>

### Automated Pump Actuation Timeline

<img src="outputs/pump_activity.png" width="90%"/>

<br/><br/>

### Event Alert Distribution

<img src="outputs/alert_distribution.png" width="90%"/>

<br/><br/>

### Telemetry Correlation Heatmap

<img src="outputs/sensor_correlation.png" width="90%"/>

<br/><br/>

### 🎥 Live Demonstration

[▶️ Watch Demo Video](Outputs/Demo.mp4)

<br/><br/>

</div>


---

<a id="verification-performed"></a>

## ✅ Verification Performed

- **Simulation Integrity:** Validated that exponential decay models for soil moisture accurately trigger the hysteresis control loop at precisely 30% and disengage at 60%.
- **Safety Interlock Testing:** Verified pump actuation is absolutely restricted when synthetic tank levels drop below the 10% threshold.
- **Frontend Hydration:** Confirmed the React dashboard successfully parses and maps the generated `sensor_readings.json` file without blocking the main browser thread.
- **Data Engineering:** Ensured Pandas correctly handles timestamps and interpolates synthetic environmental noise.

---

<a id="learning-outcomes"></a>

## 🎓 Learning Outcomes

### Embedded & Systems Engineering
- Implementing robust closed-loop control systems (Hysteresis) to protect mechanical relays.
- Designing fail-safe logic (Pump Interlocks) based on multi-variable sensor inputs.

### Data Engineering
- Constructing mathematical "Digital Twins" using NumPy to simulate physical-world phenomena (diurnal cycles, desiccation).
- Generating structured datasets (CSV/JSON) for downstream ETL consumption.

### Frontend Architecture
- Developing component-based SPAs using React 18 and Vite.
- Visualizing complex, multi-axis timeseries data effectively using Recharts.

---

<a id="future-improvements"></a>

## 🔮 Future Improvements

- [ ] **MQTT Orchestration:** Decouple the simulation engine from the frontend by introducing an MQTT broker (e.g., Mosquitto) for true real-time WebSockets streaming.
- [ ] **Predictive Machine Learning:** Ingest historical CSV logs into an XGBoost model to forecast soil desiccation rates and predict irrigation schedules 48 hours in advance.
- [ ] **Weather API Integration:** Fetch local meteorological data (OpenWeatherMap) to preemptively halt irrigation if heavy rain is forecasted.
- [ ] **Cloud Persistence:** Migrate local CSV generation to an AWS RDS (PostgreSQL) instance or TimescaleDB.
- [ ] **Mobile Operations:** Port the React dashboard to React Native for field-technician mobile access.

---

<a id="license"></a>

## 📄 License

This project is licensed under the
[Creative Commons Attribution-NonCommercial 4.0 International License](LICENSE).

Commercial usage, SaaS redistribution, monetization, or proprietary deployment is prohibited without explicit written permission from the author.

Full License: https://creativecommons.org/licenses/by-nc/4.0/

---

<div align="center">

## 👨‍💻 Author
### **CH S K CHAITANYA**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/chskchaitanya)

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/CH-S-K-CHAITANYA)

[![GitHub stars](https://img.shields.io/github/stars/CH-S-K-CHAITANYA/IoT-Smart-Agriculture-Monitoring-System?style=social)](https://github.com/CH-S-K-CHAITANYA/IoT-Smart-Agriculture-Monitoring-System)

<br/>

⭐ If you found this Agritech and Data Engineering architecture useful, consider starring the repository.

</div>