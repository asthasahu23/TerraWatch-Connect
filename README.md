<div align="center">

# TerraWatch Connect

**An IoT-based environmental monitoring and alert system for forests and mining areas.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![ESP32](https://img.shields.io/badge/ESP32-E7352C?style=flat-square&logo=espressif&logoColor=white)

[Overview](#project-overview) · [Features](#key-features) · [Demonstration](#project-demonstration) · [Setup](#installation-and-setup) · [Research](#research-publication)

<img src="./assets/photographs/terrawatch-device.webp" alt="Assembled TerraWatch Connect IoT prototype with connected environmental sensors" width="480">

*TerraWatch Connect prototype*

</div>

## Project overview

TerraWatch Connect is an IoT project designed to monitor environmental conditions in forests, mining areas, and surrounding regions. It brings sensor readings, historical trends, alerts, and a camera feed together in a single interactive dashboard.

The goal is to help identify abnormal environmental conditions and make remote monitoring easier using an ESP32-based device and a Python application built with Streamlit.

## Key features

- **Environmental monitoring:** View temperature, humidity, atmospheric pressure, soil moisture, UV index, and air-quality-related readings.
- **Interactive dashboard:** Display sensor measurements, charts, and historical trends with an adjustable refresh interval.
- **Automatic alerts:** Generate on-screen warnings, alarm sounds, and email notifications when configured thresholds are exceeded.
- **Event monitoring:** Track reported motion, shock/impulse, and rain events.
- **Camera feed:** View and control the display of a configured live camera stream.
- **Location visualization:** Display a demonstration device location on an interactive map.

> The repository contains the monitoring dashboard; the firmware and telemetry server are not included. Some dashboard values and the map location are simulated for demonstration.

## Project demonstration

### Monitoring dashboard

<p align="center">
  <img src="./assets/screenshots/telemetry-dashboard.png" alt="TerraWatch Connect dashboard displaying environmental readings and sensor metrics" width="90%">
</p>

*Interactive dashboard displaying environmental and event readings.*

### Live camera feed

<p align="center">
  <img src="./assets/screenshots/live-camera-feed.webp" alt="TerraWatch Connect dashboard showing the live camera feed" width="90%">
</p>

*Camera panel used for visual monitoring.*

### Email and alarm alerts

The application highlights abnormal sensor readings, plays an alarm, and can send an email containing the triggered warning and latest sensor data.

<!-- Add the privacy-redacted email alert screenshot here when available:
![Email alert demonstration](./assets/screenshots/email-alert.webp)
-->

### Video walkthrough

[![Watch Dashboard Demo](https://img.shields.io/badge/Watch-Dashboard%20Demo-red?style=for-the-badge&logo=youtube&logoColor=white)](https://drive.google.com/file/d/1Iy9b27-2fBUyaiudA6lGlZn3yOfDsdzF/view?usp=sharing)

*Ctrl + Click to open the video in a new tab.*

<!-- Replace with the actual video link after upload. -->

## Technologies used

| Technology | Purpose |
| --- | --- |
| Python | Monitoring application and alert logic |
| Streamlit | Interactive dashboard and visualizations |
| Pandas | Sensor data processing |
| Requests | Retrieve sensor data through HTTP |
| SMTP | Email notifications |
| ESP32 / ESP32-CAM | Embedded prototype and camera monitoring |
| Arduino IDE, C/C++ | Embedded development described in the project research |

## Hardware and circuit design

The prototype design includes an ESP32 controller, ESP32-CAM, temperature and humidity sensor (DHT11), motion sensor (PIR), pressure sensor (BMP180), GPS module, gas sensors, soil moisture sensor, rain sensor and UV sensor.

### Circuit diagram

<p align="center">
  <img src="./assets/diagrams/circuit-diagram.webp" alt="Circuit diagram showing the ESP32 and connected sensors, communication modules and power connections" width="80%">
</p>

*Supplied circuit diagram of the TerraWatch Connect hardware design.*

### Internal assembly

<p align="center">
  <img src="./assets/photographs/internal-wiring.webp" alt="Internal wiring and connected electronic components of the TerraWatch Connect prototype" width="85%">
</p>

*Internal components and sensor wiring inside the assembled device.*

## Installation and setup

Ensure Python and Git are installed. Clone the repository and install the required packages:

```bash
git clone https://github.com/asthasahu23/TerraWatch-Connect.git
cd TerraWatch-Connect
pip install -r requirements.txt
```

Configure your own telemetry API, camera stream and email settings in the application. Remove and rotate any existing hardcoded credentials before use or publication.

Run the dashboard:

```bash
streamlit run dashboard.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser. Live monitoring requires a compatible telemetry service.

## Future improvements

- Integrate additional verified sensor readings and actual GPS tracking.
- Add persistent alert history and improve notification reliability.
- Explore predictive environmental monitoring and improved power management.

## Research publication

**TerraWatch Connect: A Unified Framework for Environmental Security**  
Author: Astha Sahu  
Published in the *International Journal for Research in Applied Science & Engineering Technology (IJRASET)*, Volume 14, Issue IV, April 2026.

**[Read the research paper](https://doi.org/10.22214/ijraset.2026.79266)**

<!--
Before publishing:
- Add the assets folder to the repository root.
- Add the original dashboard demonstration video link and privacy-redacted email screenshot.
- Rotate any exposed credentials and remove sensitive values from repository history.
- Verify the circuit pin assignments before reproducing the hardware.
- Verify permission to redistribute publication-derived images.
- No repository license has been verified.
-->
