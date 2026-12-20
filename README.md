<div align="center">

# TerraWatch Connect

**An IoT-based environmental monitoring and alerting prototype for mining areas, forests, and their surrounding ecosystems.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![ESP32](https://img.shields.io/badge/ESP32-E7352C?style=flat-square&logo=espressif&logoColor=white)
![Arduino](https://img.shields.io/badge/Arduino-00979D?style=flat-square&logo=arduino&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![IoT Prototype](https://img.shields.io/badge/Status-Prototype-2E7D32?style=flat-square)

[Overview](#project-overview) · [Demonstration](#project-demonstration) · [Architecture](#system-architecture) · [Setup](#installation-and-setup) · [Research](#research-publication)

<img src="./assets/photographs/terrawatch-device.webp" alt="TerraWatch Connect assembled environmental monitoring prototype with its enclosure, GPS module, PIR sensor, solar panel, rain sensor and soil moisture probe" width="520">

*TerraWatch Connect physical prototype — the assembled sensor monitoring unit and external sensing modules.*

</div>

## Project overview

TerraWatch Connect brings environmental telemetry, event monitoring, hazard indicators, and camera-based observation together in a single interface. Designed as an Internet of Things (IoT) prototype for mining operations and neighbouring forest areas, it explores how low-cost embedded sensing can help monitoring personnel identify abnormal environmental conditions and investigate events remotely.

The project combines an ESP32-based sensing device, a Python dashboard built with Streamlit, HTTP-based telemetry retrieval, configurable threshold rules, email notifications, and a camera feed. It provides a near-real-time view of sensor measurements, historical trends, and event indicators, without requiring users to inspect individual sensor modules manually.

**Project scope:** This repository contains the monitoring-dashboard implementation. The physical prototype and broader embedded-system design are documented in the associated research paper and photographs. The embedded firmware, telemetry server, and database schema are not included in the supplied repository snapshot.

### Problem statement

Mining activities near ecologically sensitive forests create a need to observe both operational hazards and environmental changes. Manual inspections are intermittent, individual sensors often operate in isolation, and an abnormal reading can be difficult to interpret without historical measurements or visual context.

TerraWatch Connect addresses this problem by consolidating multiple data sources, presenting changing conditions in an accessible dashboard, and generating a notification when configured threshold rules detect an abnormal reading. It is intended as an exploratory monitoring tool, not a certified industrial safety system.

### Proposed solution

- Collect environmental and movement-related signals through a multi-sensor embedded device.
- Retrieve timestamped telemetry through an external HTTP data service.
- Visualize the latest measurements, historical trends, binary event indicators, and a device-location demonstration.
- Evaluate the latest sensor record against configurable rules and provide on-screen, audio, and email notifications.
- Display the camera feed for visual inspection when an operator enables it.

## Table of contents

- [Key features](#key-features)
- [Project demonstration](#project-demonstration)
- [Technology stack](#technology-stack)
- [Hardware and circuit design](#hardware-and-circuit-design)
- [System architecture](#system-architecture)
- [Application workflow](#application-workflow)
- [Technical implementation](#technical-implementation)
- [Telemetry API contract](#telemetry-api-contract)
- [Project structure](#project-structure)
- [Installation and setup](#installation-and-setup)
- [Usage guide](#usage-guide)
- [Testing and results](#testing-and-results)
- [Security and deployment](#security-and-deployment)
- [Limitations and future enhancements](#limitations-and-future-enhancements)
- [Research publication](#research-publication)
- [License](#license)

## Key features

| Feature | Implementation |
| --- | --- |
| Live telemetry snapshot | Periodically fetches sensor records, parses timestamps, and selects the newest reading. |
| Multi-parameter monitoring | Displays temperature, humidity, atmospheric pressure, UV index, soil moisture, CO-related readings, altitude, and event fields supplied by the API. |
| Customizable refresh | Dashboard refresh interval can be adjusted from 5 to 60 seconds, with a default of 10 seconds. |
| Historical analytics | Plot temperature, humidity, pressure, soil moisture, and CO trends from the returned records. |
| Event monitoring | Visualize binary event fields for motion, shock/impulse detection, and rain. |
| Threshold-based alerts | Evaluate configured numerical thresholds and highlight abnormal values in the sensor table. |
| Email notifications | Send an SMTP email containing the triggered warning messages and latest sensor record, with a per-session cooldown. |
| Audible warnings | Load the repository's alarm audio file for playback through the dashboard when rules are triggered. |
| Live camera panel | Show or hide an external camera feed using Streamlit controls. |
| Device-location visualization | Display a map marker using a simulated location in the supplied dashboard; incoming missing or non-positive GPS values also receive a demonstration fallback. |
| Resilience | Apply a request timeout, handle empty responses, report fetching errors, and fall back to an unstyled table when styling fails. |

## Project demonstration

### Dashboard walkthrough

> **[DEMO_VIDEO_URL]** — dashboard demonstration recording to be uploaded. The recording should show the running Streamlit application, live telemetry cards, historical charts, alert behavior, location visualization, and camera panel.

<!-- After uploading the authentic dashboard recording to GitHub Releases or an external video-hosting service, replace the placeholder above with:
[![Watch the TerraWatch Connect dashboard demonstration](./assets/videos/dashboard-demo-thumbnail.png)]([DEMO_VIDEO_URL])
Use a thumbnail taken from the actual recording. Do not embed an unsupported video player.
-->

### Monitoring dashboard

<p align="center">
  <img src="./assets/screenshots/telemetry-dashboard.png" alt="TerraWatch Connect Streamlit dashboard with a timestamped live telemetry snapshot, environmental metrics and demonstration sensor cards" width="92%">
</p>

*Figure 1. The monitoring dashboard shown in the research paper. It displays the latest environmental and event readings alongside additional demonstration metrics. Some cards, such as wind and battery values, are simulated in the current source code.*

### Internal hardware assembly

<p align="center">
  <img src="./assets/photographs/internal-wiring.webp" alt="Open TerraWatch Connect enclosure showing connected microcontroller boards, sensor modules, wiring harnesses and illuminated indicator LEDs" width="88%">
</p>

*Figure 2. Physical internal wiring of the assembled device. The photograph documents the embedded electronics, connected sensor boards, and integration of the individual modules inside the enclosure.*

### Threshold-triggered email alert

> **[ALERT_SCREENSHOT_PATH]** — add the supplied alert-email screenshot as a privacy-redacted copy at `assets/screenshots/email-alert.webp`.

<!-- Once the original email screenshot has had personal addresses and sensitive location values masked, uncomment this reference:
<p align="center">
  <img src="./assets/screenshots/email-alert.webp" alt="TerraWatch Connect email showing a temperature threshold breach, triggered warning text and the corresponding sensor readings" width="340">
</p>
-->

*Figure 3. Example email notification generated after a temperature threshold breach. The notification identifies the triggering condition and includes the most recent sensor snapshot, allowing recipients to review the context of the alert. Personal email addresses and sensitive location values should be masked before publishing this screenshot.*

### Live camera feed

<p align="center">
  <img src="./assets/screenshots/live-camera-feed.webp" alt="Local Streamlit application displaying the camera feed with Show Live Feed and Hide Live Feed buttons and the refresh interval slider" width="92%">
</p>

*Figure 4. Live camera-feed demonstration in the locally running dashboard, showing the camera display and user controls. The current implementation embeds a configured external stream; it does not perform automated image recognition.*

## Technology stack

| Category | Technology | Role |
| --- | --- | --- |
| Application | Python | Telemetry polling, data transformation, rules, alerts, and dashboard logic. |
| User interface | Streamlit, HTML, CSS | Interactive controls, metric cards, charts, maps, and customized dark styling. |
| Data processing | Pandas | JSON-to-DataFrame conversion, timestamp parsing, sorting, numeric coercion, and tabular formatting. |
| Integration | Requests, HTTP, JSON | Retrieve data from the configured external telemetry service. |
| Notifications | Python `smtplib`, MIME email, SMTP with STARTTLS | Construct and transmit threshold-triggered email messages. |
| Embedded prototype | ESP-WROOM-32 / ESP32, ESP32-CAM | Sensor collection, wireless communication, and visual monitoring, as documented in the hardware design. |
| Firmware design | C/C++, Arduino IDE | Embedded-development environment described in the research paper; firmware source is not in this repository. |
| Data storage | MySQL (research design) | Historical telemetry storage described in the paper; database implementation and schema are not supplied. |

The dependency manifest also declares NumPy, Pillow, python-dotenv, and email-validator. The active dashboard code does not directly import these packages.

## Hardware and circuit design

### Sensor and module overview

The physical design combines environmental, motion, communication, and power-related components. The following components are identified in the supplied circuit diagram, photographs, research paper, or dashboard interface. Their presence in the design does not imply that every reading is integrated into the active software.

| Component | Purpose / design role |
| --- | --- |
| ESP32 / ESP-WROOM-32 | Main embedded controller for data acquisition and communication. |
| ESP32-CAM | Visual observation and camera streaming. |
| DHT11 | Temperature and humidity sensing. |
| PIR sensor | Motion indication. |
| BMP180 | Atmospheric pressure sensing. |
| NEO-6M GPS module | Geographic positioning in the hardware design. |
| MQ-2 / MQ-135 gas sensors | Smoke and air-quality-related sensing in the circuit design. The software also displays a CO-related field labeled MQ-7; the exact installed gas sensor requires confirmation. |
| Capacitive soil moisture sensor | Monitor soil moisture conditions. |
| Rain sensor | Rain-state indication. |
| Flame sensor | Flame indication in the circuit design; the corresponding alert rule is commented out in the dashboard. |
| UV sensor | UV-related environmental monitoring. |
| MPU6050, LM393 modules, and wind sensor | Additional motion/vibration, comparator-based sensing, and wind-related components shown in the diagram. |
| SIM800L | Cellular communication module shown in the circuit design; its operational integration is not verifiable from the repository. |
| Solar panel / power source | Visible in the prototype; sustained solar operation and energy autonomy have not been verified. |

The research methodology additionally mentions a sound sensor, ultrasonic sensor, RFID module, buzzer, and I2C LCD. Their complete firmware and integration tests are not included in the available software.

### Circuit diagram

<p align="center">
  <img src="./assets/diagrams/circuit-diagram.webp" alt="Detailed TerraWatch Connect circuit diagram showing ESP32 and ESP32-CAM, GPS, cellular module, air quality, pressure, motion, flame, UV, soil moisture, wind and rain sensors with interconnections" width="85%">
</p>

*Figure 5. Supplied circuit diagram documenting the intended internal sensor interconnections, microcontroller connections, communication modules, and power paths. This is an architectural reference; exact GPIO labels, supply voltages, electrical compatibility, and firmware pin assignments must be independently verified before reproducing the circuit.*

## System architecture

The following architecture separates the hardware and data-service design described in the research paper from the verified dashboard code provided in the repository.

```mermaid
flowchart LR
    subgraph Device["Embedded prototype — documented design"]
        S["Environmental and event sensors"] --> MCU["ESP32 controller"]
        CAM["ESP32-CAM"]
    end
    subgraph Data["External data layer — not included in repository"]
        API["Telemetry HTTP service"]
        STORE[("MySQL storage — research design")]
        STORE -.-> API
    end
    subgraph Dashboard["Verified Python / Streamlit application"]
        POLL["HTTP polling and JSON parsing"] --> DF["Pandas: normalize and sort"]
        DF --> UI["Metrics, tables and charts"]
        DF --> RULES["Threshold evaluation"]
        DF --> MAP["GPS demonstration / map"]
        RULES --> ALERT["Visual and audio alerts"]
        RULES --> MAIL["SMTP email notification"]
        CAMERA["Embedded camera panel"]
    end
    MCU -. "Architectural data transmission" .-> API
    API -->|"JSON records"| POLL
    CAM -. "Configured stream" .-> CAMERA
    UI --> OP["Monitoring user"]
    MAP --> OP
    ALERT --> OP
    CAMERA --> OP
    MAIL --> OP
```

**Data boundary:** The dashboard is an HTTP client, not the telemetry ingestion server. The paper describes Wi-Fi data transmission and MySQL storage, but the supplied source contains neither the service implementation nor SQL definitions. The PHP dashboard and SMS notifications mentioned in the paper are not verified by the active Streamlit code.

[View the original system context and data-flow diagram from the research paper](./assets/diagrams/data-flow-diagram.png).

## Application workflow

```mermaid
flowchart TD
    A["Start Streamlit dashboard"] --> B["Fetch telemetry from configured API"]
    B --> C{"Records available?"}
    C -- No --> D["Show empty-response warning"]
    C -- Yes --> E["Parse timestamps and sort newest first"]
    E --> F["Select latest record"]
    F --> G["Evaluate configured thresholds"]
    G --> H["Render metrics, history, events and map"]
    G --> I{"Threshold breached?"}
    I -- Yes --> J["Display warning and alarm audio"]
    J --> K{"More than 60 seconds since last email attempt?"}
    K -- Yes --> L["Send alert email and update cooldown"]
    K -- No --> M["Wait for next refresh"]
    L --> M
    I -- No --> N["Display no detected threshold breach"]
    N --> M
    H --> M
    D --> M
    M --> B
    B -. "Request or parsing failure" .-> O["Display fetch error"]
    O --> M
```

The application continuously repeats this cycle using the user-selected refresh interval. Camera visibility and email timing are stored in Streamlit session state.

## Technical implementation

### Telemetry processing and visualization

The dashboard uses `requests.get(API_URL, timeout=10)` to retrieve a JSON response with a `data` array. It converts the records into a Pandas DataFrame, parses timestamps with error coercion, and sorts them in descending timestamp order.

The newest record is used for metric cards and the alert engine; the full returned dataset is used to display the table and time-series charts. Numeric conversion is applied to chart data, and the charts are rendered only when the relevant columns are present.

### Rule-based alert engine

The current implementation uses deterministic rules rather than an AI or machine-learning model. Threshold values are maintained in the `THRESHOLDS` dictionary inside `dashboard.py`.

| Rule | Condition in the current code |
| --- | --- |
| Temperature | Greater than 40 |
| Relative humidity | Below 20 |
| Atmospheric pressure | Below 950 or above 1050 |
| UV index | Greater than 7 |
| Shock/impulse event | Event value equals 1 |
| Air-quality indicator | Greater than 150, checked against supported field aliases |
| CO-related indicator | Greater than 50 |
| Soil moisture | Below 20 |

These are the **prototype's configured thresholds**, not validated regulatory, occupational, or medical safety limits. Sensor units, calibration, field mappings, and alert criteria require domain validation before operational use.

When a rule triggers, the dashboard renders the associated warning, attempts to play the local alarm audio, and assembles an email containing all warning messages and the latest sensor readings. Email attempts are throttled to more than 60 seconds apart within the same dashboard session. The cooldown prevents frequent repeat attempts but is not persistent or shared across users.

### Visual and event monitoring

- The raw sensor table uses conditional styling to highlight abnormal values.
- Dedicated line charts show available environmental, soil moisture, and CO trends.
- Binary fields are rendered as an event timeline, where reported values represent event states.
- The camera panel uses an iframe with a configurable external stream address and show/hide controls.

### Simulated data and GPS

The current code generates illustrative wind speed, wind direction, sound intensity, light intensity, vibration, and battery-level values. The gas-leak demonstration value is fixed at zero. These values are not hardware telemetry and must not be treated as evidence of actual environmental conditions.

The map marker also uses simulated coordinates which are occasionally updated with a random offset. Although invalid or missing incoming GPS fields are replaced in the telemetry table with fallback coordinates, the map itself reads the simulated session-state values rather than real API coordinates.

### Engineering challenges and approaches

| Challenge | Approach visible in the implementation | Current constraint |
| --- | --- | --- |
| Heterogeneous sensor records | Conditional column checks, timestamp parsing, numeric coercion, and display-name mappings | No formal schema validation; some conversion errors are silently ignored. |
| Repeated abnormal readings | Per-session email cooldown | No durable alert history, delivery confirmation, or cross-session deduplication. |
| Empty or unavailable telemetry | Request timeout, empty-data warning, and outer exception handling | No retry backoff or persistent offline buffer. |
| Interpretability of many signals | Snapshot cards, charts, event timelines, conditional highlighting, and camera view | Simulated data still needs prominent labeling within the UI itself. |

## Telemetry API contract

The dashboard calls an externally configured endpoint using HTTP GET. The request implementation does not construct a payload or explicitly attach authorization headers. The server route, authentication policy, response status contract, and database schema are not part of this repository.

| Field | Meaning in the dashboard |
| --- | --- |
| `timestamp` | Measurement time, used for chronological ordering. |
| `temperature`, `humidity`, `pressure`, `uv_index` | Environmental readings. |
| `soil_moisture`, `CO_Quality`, `altitude` | Additional numeric readings. |
| `Air_Purity`, `air_quality`, or `AQI` | Supported air-quality field aliases. |
| `pir_motion`, `gunfire`, `RAIN_Sensing` | Binary event fields; `gunfire` is the legacy key displayed as a shock/impulse indicator. |
| `gps_lat`, `gps_lon` | Incoming coordinate fields, when present. |
| `ir_detect` | Optional flame-related field; its associated alert rule is disabled in the current code. |

Example JSON response for a development fixture (illustrative values, not measured project data):

```json
{
  "data": [
    {
      "timestamp": "2026-03-09T10:30:00Z",
      "temperature": 42.0,
      "humidity": 55.0,
      "pressure": 1013.2,
      "uv_index": 3.0,
      "soil_moisture": 38.0,
      "CO_Quality": 0.4,
      "air_quality": 45.0,
      "pir_motion": 0,
      "gunfire": 0,
      "RAIN_Sensing": 1,
      "altitude": 250.0
    }
  ]
}
```

The example would satisfy the temperature-alert condition if returned as the latest record by a configured development service.

## Project structure

Existing repository snapshot:

```text
TerraWatch-Connect/
├── dashboard.py          # Streamlit monitoring application and alert logic
├── requirements.txt      # Python dependency manifest
├── Alarm.mp3             # Local alert audio asset
└── procfile              # Process declaration (requires review for Streamlit)
```

Recommended documentation additions:

```text
TerraWatch-Connect/
├── README.md
└── assets/
    ├── photographs/
    │   ├── terrawatch-device.webp
    │   └── internal-wiring.webp
    ├── diagrams/
    │   ├── circuit-diagram.webp
    │   └── data-flow-diagram.png
    ├── screenshots/
    │   ├── telemetry-dashboard.png
    │   ├── live-camera-feed.webp
    │   └── email-alert.webp          # Pending: redacted screenshot
    └── videos/
        └── dashboard-demo-thumbnail.png  # Pending: video thumbnail
```

The external server, firmware, SQL schema, tests, and deployment configuration are not present in the supplied source tree.

## Installation and setup

### Prerequisites

- Python 3 and pip. The repository does not declare or pin a specific Python version; Python 3.10 or newer is a suggested starting point, subject to dependency compatibility.
- Git.
- An accessible telemetry API that returns the JSON structure described above.
- Valid camera stream and SMTP configuration for those optional integrations.
- The provided alarm audio file in the project directory.

### 1. Obtain the repository

```bash
git clone https://github.com/asthasahu23/TerraWatch-Connect.git
cd TerraWatch-Connect
```

Alternatively, extract the supplied repository archive and open its directory. The clone URL is provided by the project owner; live repository access was not independently confirmed.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on Linux/macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure integrations safely

**Important:** the supplied version hardcodes the telemetry URL, camera URL, and SMTP credentials. Remove hardcoded credentials and use environment variables or Streamlit secrets before running outside a controlled local environment or publishing the source.

Suggested environment-variable names (proposed configuration; the current code does not read these variables automatically):

```dotenv
API_URL=YOUR_TELEMETRY_API_URL
CAMERA_URL=YOUR_CAMERA_STREAM_URL
EMAIL_SENDER=YOUR_TEST_SENDER_EMAIL
EMAIL_PASSWORD=YOUR_SMTP_APP_PASSWORD
EMAIL_RECEIVER=YOUR_TEST_RECIPIENT_EMAIL
```

To implement this improvement, load the values from the environment in `dashboard.py` (for example, via `os.environ` or `os.getenv`), validate required settings, and replace the hardcoded configuration and camera address. If using a local `.env` file, load it explicitly and exclude it from version control. Use a test recipient and disable email sending when testing without SMTP.

### 5. Run the dashboard

```bash
python -m streamlit run dashboard.py
```

Open the local application at `http://localhost:8501` (Streamlit's usual default, if the port is available).

This startup command matches the application framework. It has not been tested against the actual remote telemetry service, camera, or SMTP account because those services and safe test credentials are not included.

## Usage guide

1. Start the configured dashboard and wait for the first telemetry poll.
2. Set the refresh interval in the sidebar according to the monitoring scenario.
3. Review the latest environmental snapshot and its timestamp.
4. Scroll through the formatted sensor records, trend charts, and event timeline.
5. Click **Show Live Feed** to view the configured camera stream; use **Hide Live Feed** to dismiss it.
6. Review triggered warning messages when a reading breaches a configured threshold.
7. If SMTP is configured, check the test recipient's inbox for the warning and accompanying sensor snapshot.
8. Treat demonstration-only cards and the location marker as simulated, not measured values.

## Testing and results

The research paper reports controlled prototype testing, sensor integration, periodic dashboard updates, notifications, and visual monitoring. The supplied photos and screenshots document the assembled device, dashboard, camera panel, and a temperature-triggered email example.

| Check | Available evidence |
| --- | --- |
| Python syntax | `dashboard.py` successfully passed Python bytecode compilation during documentation review. |
| Hardware assembly | Physical device and open-enclosure photos. |
| Dashboard visualization | Screenshot in the research publication. |
| Email alert example | Supplied email screenshot showing a temperature warning and latest readings. |
| Camera panel | Supplied screenshot of the locally running application. |
| Refresh behavior | Source defines a 10-second default and a selectable 5–60-second interval. |
| Automated / field tests | No automated suite, calibration records, field reliability study, coverage report, or verified performance benchmark was supplied. |

Repeat the syntax check locally:

```bash
python -m py_compile dashboard.py
```

Recommended next QA steps include unit tests for each threshold boundary, mock HTTP-response tests for malformed and empty data, email-cooldown tests, camera availability checks, and calibrated sensor-to-reference comparisons.

## Security and deployment

- The repository contains embedded SMTP credentials and configured service addresses. **Revoke and rotate any real exposed credentials immediately**, remove hardcoded secrets from the source, and review repository history before public release. Do not commit credentials, private camera links, or sensitive telemetry.
- SMTP uses STARTTLS, and HTTP requests include a timeout. The dashboard does not provide its own authorization, user roles, or encrypted telemetry transport guarantees.
- Replace blanket exception handlers and add configuration validation, structured logging, retry backoff, and authorization where appropriate.
- The existing lowercase `procfile` contains a direct Python command. For deployment through a Streamlit-compatible platform, review target platform conventions and configure a Streamlit startup command with the required host, port, and secrets.
- No verified production deployment, public live demo URL, or CI/CD pipeline is included. Local operation and documented prototype demonstrations are the supported scope.

## Limitations and future enhancements

**Current limitations**

- The supplied repository contains only the dashboard and its dependencies/assets; it is not an independently runnable end-to-end IoT stack without a compatible telemetry service.
- Some displayed readings and the location marker are simulated.
- Hardware calibration, device autonomy, actual communication range, and reliability have not been independently verified.
- Alerting is tied to the dashboard session and is not designed as a durable safety-critical notification system.
- The project paper refers to MySQL, SMS, longer-range networking, and a PHP dashboard; those elements are not confirmed by the supplied active implementation.

**Potential improvements**

- Publish the embedded firmware and ingestion service with a documented API and database schema.
- Replace synthetic display values and simulated map positions with validated hardware measurements, marking unavailable data clearly.
- Introduce persistent alert state, audit logs, acknowledgments, delivery retries, and user-defined notification rules.
- Add secret management, authenticated telemetry access, secure camera streaming, and automated testing.
- Explore calibrated predictive anomaly detection, energy monitoring, solar power validation, and expanded environmental sensor coverage.

## Research publication

The project is documented in the research article **TerraWatch Connect: A Unified Framework for Environmental Security**, authored by **Astha Sahu** and published in the *International Journal for Research in Applied Science & Engineering Technology (IJRASET)*, Volume 14, Issue IV, April 2026, pp. 164–168.

**DOI:** [10.22214/ijraset.2026.79266](https://doi.org/10.22214/ijraset.2026.79266)

The paper explains the motivation for unified mining and forest monitoring, embedded hardware methodology, data-flow design, prototype testing, and possible future enhancements. It provides the broader project context; this README distinguishes the research design from features verifiable in the current repository.

| Resource | Description | Link |
| --- | --- | --- |
| Research article | Published project methodology, hardware, architecture, results, and discussion | [Read the research paper](https://doi.org/10.22214/ijraset.2026.79266) |
| Circuit design | Supplied circuit diagram of the integrated hardware and sensor connections | [View circuit diagram](./assets/diagrams/circuit-diagram.webp) |
| Data-flow diagram | Context and level-1 data-flow diagrams from the research paper | [View data flow](./assets/diagrams/data-flow-diagram.png) |
| Dashboard evidence | Dashboard snapshot from the research paper | [View dashboard](./assets/screenshots/telemetry-dashboard.png) |

## License

No license file was present in the supplied repository snapshot. A project license has not been verified; select a license deliberately before distributing the repository under open-source terms.

[GitHub repository](https://github.com/asthasahu23/TerraWatch-Connect)

<!--
MAINTAINER CHECKLIST — hidden when rendered on GitHub

MEDIA
- [ ] Add the assets/ directory from the supporting asset bundle to the repository root.
- [ ] [DEMO_VIDEO_URL]: upload the original dashboard walkthrough to a suitable hosting platform and replace the placeholder with the verified video link.
- [ ] Save a genuine video thumbnail at assets/videos/dashboard-demo-thumbnail.png and enable the commented clickable thumbnail.
- [ ] [ALERT_SCREENSHOT_PATH]: mask personal sender/recipient addresses and sensitive coordinates in the supplied original alert screenshot; save it as assets/screenshots/email-alert.webp and enable the commented image reference.
- [ ] Optional: [LIVE_APPLICATION_URL] if a public deployment becomes available.
- [ ] Verify the rights to redistribute publication-derived figures; the DOI is the authoritative paper link.
- [ ] A local copy of the paper may be added at docs/terrawatch-research-paper.pdf if redistribution is permitted.

ACCURACY / PUBLICATION
- [ ] Rotate potentially exposed credentials and remove them from repository history as appropriate.
- [ ] Confirm actual embedded component inventory and pin assignments against the circuit and firmware.
- [ ] Confirm whether the external server, MySQL, SMS, and long-range connectivity are implemented and supply evidence before claiming them as verified.
- [ ] Distinguish measured telemetry from demonstration values in the application itself.
- [ ] Verify the GitHub clone URL, dependency compatibility, and startup against a controlled telemetry API.
- [ ] Confirm camera stream and SMTP test setup without exposing private URLs, accounts, or location information.
- [ ] Correct the Procfile configuration if deploying to a hosted platform.
- [ ] Select a repository license if desired.
- [ ] Optional: [LINKEDIN_PROFILE_URL], [PORTFOLIO_URL], [PROFESSIONAL_EMAIL] if the owner wishes to add public professional contact links.
- Individual contributions section omitted as requested.
-->
