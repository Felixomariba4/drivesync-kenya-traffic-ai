# DriveSync Kenya 🚗🇰🇪

**An open-source AI training framework for autonomous traffic perception, sensor fusion, and road-hazard detection tailored to Kenyan roads.**

## Why This Project Exists
Most autonomous driving datasets are trained on clean Western highways. Kenyan roads present unique, real-world challenges—mixed traffic (*matatus*, *boda bodas*, pedestrians), unmarked lanes, speed bumps, potholes, and unpredictable traffic bottlenecks. 

**DriveSync Kenya** is a community-driven initiative to build the open-source data pipelines, annotation standards, and baseline AI models needed to train self-driving and driver-assist systems for African road environments.

## Core Goals
* **Multimodal Data Ingestion:** Sync camera video, GPS, and smartphone/vehicle IMU telemetry.
* **Kenyan Traffic & Hazard Perception:** Detect and classify *matatus*, *boda bodas*, pedestrians, potholes, speed bumps, and sudden braking events.
* **Cooperative V2V / Road Alerts:** Lay the groundwork for early road-hazard warnings and traffic-flow prediction.
* **Simulation & Safety First:** Train and validate models in simulation and passive alert/logging mode.

## How You Can Contribute
This project is open to contributors (ML engineers, Python developers, data annotators, and transport enthusiasts).
1. Check the **[Issues](https://github.com/<Felixomariba4>/drivesync-kenya/issues)** tab for `good first issue` tasks.
2. Read **[CONTRIBUTING.md](./CONTRIBUTING.md)** for setup and Pull Request guidelines.
3. Fork the repository, work on a feature branch, and open a Pull Request.

## Project Structure
```text
drivesync-kenya/
├── configs/
│   └── kenya_road_classes.yaml   # Object & road hazard taxonomy
├── src/
│   └── pipeline_stub.py          # Starter data/telemetry ingestion template
├── CONTRIBUTING.md               # How to contribute to this project
├── requirements.txt              # Python dependencies
└── LICENSE                       # MIT License
