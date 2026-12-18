# AimEye — Balloon Detection and Automatic Tracking

**Find it. Track it. Point at it.**

AimEye is an autonomous balloon detection and tracking system built using a Raspberry Pi 3 B+ and an Arduino Uno. It combines real-time computer vision, a YOLO26 Nano model, and a belt-driven pan-tilt mechanism to detect balloons, track their movement, and direct a camera-mounted laser module toward the detected target.

**Project Status:** Completed — December 2026

**Institution:** Faculty of Artificial Intelligence, Kafr El-Sheikh National University

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Hardware Components](#hardware-components)
- [3D-Printed Mechanical Structure](#3d-printed-mechanical-structure)
- [Wiring and Power](#wiring-and-power)
- [Wiring Diagrams](#wiring-diagrams)
- [Software and AI Model](#software-and-ai-model)
- [How It Works](#how-it-works)
- [Installation and Setup](#installation-and-setup)
- [Serial Communication Protocol](#serial-communication-protocol)
- [Performance and Results](#performance-and-results)
- [Safety](#safety)
- [Limitations and Future Improvements](#limitations-and-future-improvements)
- [Repository Structure](#repository-structure)
- [Team](#team)
- [Credits](#credits)
- [License](#license)

---

## Overview

AimEye is an embedded computer vision and motion-control project designed to detect and automatically track balloons.

The system uses a Logitech C270 camera connected to a Raspberry Pi 3 B+ to capture images and run a lightweight YOLO26 Nano object detection model using TensorFlow Lite.

Once a balloon is detected, the Raspberry Pi communicates with an Arduino Uno through USB serial communication. The Arduino controls two stepper motors through a CNC Shield V3.0 and A4988 drivers, moving a belt-driven pan-tilt mechanism to follow the detected object.

A low-power laser module is mounted alongside the camera and is controlled by the system.

The complete system operates locally without requiring an active internet connection during normal operation.

## Features

- **Balloon Detection:** Detects balloons using a custom-trained YOLO26 Nano model.
- **On-Device AI:** Runs inference locally on the Raspberry Pi.
- **Automatic Tracking:** Tracks detected balloon movement using image coordinates.
- **Pan-Tilt Mechanism:** Uses two NEMA 17 stepper motors and a belt-driven mechanical assembly.
- **Arduino Motion Control:** Uses an Arduino Uno and CNC Shield V3.0.
- **Laser Control:** Controls a low-power laser module through an electronic switching circuit.
- **Automatic Scanning:** Scans the surroundings when no balloon is detected.
- **Serial Communication:** Connects the Raspberry Pi and Arduino using USB serial communication.
- **Standalone Operation:** Does not require a laptop or internet connection during normal operation.

## System Architecture

```mermaid
flowchart TD
    A[Logitech C270 Camera] --> B[Raspberry Pi 3 B+]
    B --> C[YOLO26 Nano TFLite Model]
    C --> D[Balloon Detection and Tracking]
    D --> E[Pan-Tilt Position Calculation]
    E --> F[USB Serial Communication]
    F --> G[Arduino Uno]
    G --> H[CNC Shield V3.0]
    H --> I[A4988 Drivers]
    I --> J[Pan Stepper Motor]
    I --> K[Tilt Stepper Motor]
    G --> L[Laser Control Circuit]
```

## Hardware Components

| Component | Quantity | Description |
|---|---:|---|
| Raspberry Pi 3 B+ | 1 | Main processing unit |
| Logitech C270 | 1 | USB camera |
| Arduino Uno | 1 | Motion controller |
| CNC Shield V3.0 | 1 | Stepper motor expansion board |
| A4988 Drivers | 2 | Stepper motor drivers |
| NEMA 17 Motors | 2 | Pan and tilt movement |
| Minebea 17PM-K440UP01CA | 2 | Stepper motor model |
| GT2 Timing Belts | 2 | Belt-driven mechanism |
| GT2 20T Pulleys | 2 | Motor pulleys |
| 3D-Printed Pulleys | As required | Mechanical transmission |
| 3D-Printed PETG Parts | As required | Pan-tilt structure |
| Tripod | 1 | Mechanical base |
| Laser Module | 1 | Red 5V, 5mW module |
| Lithium Battery Pack | 1 | 12V motor supply |
| Power Bank | 1 | Raspberry Pi power supply |
| Breadboard and Jumper Wires | As required | Electrical connections |

## 3D-Printed Mechanical Structure

The supplied mechanical STL files, measured dimensions, and mesh notes are documented in the [3D models README](3d-models/README.md).

## Wiring and Power

### Stepper Motor Connections

The CNC Shield uses the following pin assignments:

| Function | Arduino Pin | CNC Shield Connection |
|---|---|---|
| Pan STEP | D12 | A.STEP |
| Pan DIR | D13 | A.DIR |
| Tilt STEP | D3 | Y.STEP |
| Tilt DIR | D6 | Y.DIR |
| Driver Enable | D8 | EN |

The A.STEP and A.DIR jumpers are used to connect the corresponding axis signals to the required Arduino pins.

### Laser Control

| Function | Arduino Pin |
|---|---|
| Laser Control | D11 |
| Shield Connection | Z+ signal |

The laser is controlled through a transistor/MOSFET switching circuit.

### Power Distribution

- The 12V lithium battery pack supplies the stepper motor drivers through the CNC Shield.
- The Raspberry Pi receives power from a separate 5V power bank.
- The Arduino Uno connects to the Raspberry Pi through USB.
- The motor supply must never be connected directly to the Raspberry Pi.

### Electrical Precautions

- Use a suitable capacitor across the motor power supply.
- Observe correct power-supply polarity.
- Set the A4988 current limit according to the motor specifications.
- Never connect or disconnect a stepper motor while its driver is powered.
- Ensure adequate cooling for the A4988 drivers.
- Use suitable battery protection and a fuse.

## Wiring Diagrams

The wiring diagrams are published as browser-rendered HTML pages:

| Language | Live diagram | Source HTML |
|---|---|---|
| English | [View the English wiring diagram](https://mohamed-bailgh.github.io/AimEye/AimEye_Wiring_Diagram_EN.html) | [AimEye_Wiring_Diagram_EN.html](hardware/wiring-diagrams/AimEye_Wiring_Diagram_EN.html) |
| Arabic | [View the Arabic wiring diagram](https://mohamed-bailgh.github.io/AimEye/AimEye_Wiring_Diagram_AR.html) | [AimEye_Wiring_Diagram_AR.html](hardware/wiring-diagrams/AimEye_Wiring_Diagram_AR.html) |

Open the [wiring diagrams landing page](https://mohamed-bailgh.github.io/AimEye/). To publish with the included workflow, GitHub Pages must use **GitHub Actions** as its build and deployment source in repository **Settings > Pages**.

**Missing illustrations:** The original English and Arabic HTML reference `raspberry-pi-3bplus.svg`, `arduino-uno-r3.svg`, and `a4988.svg` under `hardware/wiring-diagrams/assets/`, but those assets are not included. The pages' embedded diagrams and text remain available, while these three component-image slots will be missing. No substitute artwork is included.

## Software and AI Model

### Raspberry Pi

| Component | Technology |
|---|---|
| Operating System | Raspberry Pi OS Debian 13 Trixie |
| Architecture | 64-bit ARM |
| Programming Language | Python 3.13 |
| Computer Vision | OpenCV |
| Numerical Processing | NumPy |
| AI Runtime | LiteRT |
| Communication | PySerial |

### Arduino

| Component | Technology |
|---|---|
| Board | Arduino Uno |
| Development Environment | Arduino IDE |
| Motion Library | AccelStepper |
| Motor Drivers | A4988 |

### AI Model

The balloon detection model was trained using the Roboflow platform.

| Property | Value |
|---|---|
| Model | YOLO26 Nano |
| Detection Class | balloon |
| Dataset Images | 100 |
| Training Images | 70 |
| Validation Images | 20 |
| Test Images | 10 |
| Total Annotations | 122 |
| Export Format | TensorFlow Lite |
| Quantization | W8A32 |
| Input Shape | `[1, 3, 480, 480]` |
| Output Shape | `[1, 5, 4725]` |
| Model Size | Approximately 2.7 MB |

**Inference Configuration**

| Parameter | Value |
|---|---:|
| Confidence Threshold | 0.25 |
| IoU Threshold | 0.45 |
| CPU Threads | 4 |
| Input Resolution | 480 × 480 |

The exported model is optimized for deployment on resource-constrained hardware.

## How It Works

The system follows this workflow:

1. **Image Capture:** The Logitech C270 captures video frames.
2. **Preprocessing:** The Raspberry Pi prepares each frame for model inference.
3. **Object Detection:** YOLO26 Nano detects balloons and estimates their bounding boxes.
4. **Position Calculation:** The system calculates the target's position relative to the image center.
5. **Serial Communication:** The Raspberry Pi sends movement commands to the Arduino.
6. **Motor Control:** The Arduino controls the pan and tilt stepper motors using AccelStepper.
7. **Tracking:** The mechanism adjusts its position to follow the detected balloon.
8. **Scanning:** When no balloon is visible, the system performs its scanning behavior.
9. **Laser Control:** The laser is controlled according to the system's target-lock and safety logic.

## Installation and Setup

### 1. Update Raspberry Pi

```bash
sudo apt update
sudo apt full-upgrade -y
```

### 2. Install System Dependencies

```bash
sudo apt install -y python3-opencv python3-numpy python3-serial v4l-utils git
```

### 3. Create Python Environment

```bash
python3 -m venv --system-site-packages ~/aimeye-env
source ~/aimeye-env/bin/activate
```

### 4. Install LiteRT

```bash
pip install ai-edge-litert
```

### 5. Clone the Repository

```bash
git clone https://github.com/Mohamed-Bailgh/AimEye.git
cd AimEye
```

### 6. Arduino Setup

1. Install Arduino IDE.
2. Install the AccelStepper library.
3. Open the Arduino firmware from `arduino/firmware/`.
4. Select Arduino Uno as the target board.
5. Upload the firmware.
6. Connect the Arduino to the Raspberry Pi through USB.

### 7. Connect the Camera

Connect the Logitech C270 camera to a Raspberry Pi USB port.

Check available video devices:

```bash
v4l2-ctl --list-devices
```

### 8. Run the System

Activate the Python environment and execute the main system entry point from the Raspberry Pi project directory.

> The final entry-point filename and exact execution command should match the committed Raspberry Pi source files.

## Serial Communication Protocol

The Raspberry Pi communicates with the Arduino using USB serial at **115200 baud**.

Commands are newline-terminated.

| Command | Description |
|---|---|
| `G pan tilt` | Move to an absolute position |
| `R dpan dtilt` | Move by relative offsets |
| `L 0` | Turn laser OFF |
| `L 1` | Turn laser ON |
| `Z` | Reset position reference |
| `S` | Stop movement |
| `P` | Return current position |
| `?` | Display available commands |

## Performance and Results

### Model Evaluation

| Metric | Result |
|---|---:|
| Validation mAP50 | 90.08% |
| Validation mAP50–95 | 85.85% |
| Validation mAP75 | 86.31% |
| Test True Positives | 12 |
| Test False Positives | 0 |
| Test False Negatives | 0 |

The test results were obtained on a small test set of 10 images at a confidence threshold of 0.20.

#### Detection Example

The following image shows an actual balloon detection result captured during testing on the deployed model.

![Balloon Detection Result](media/images/balloon_detection_result.jpg)

#### Evaluation Plots

**Precision-Recall Curve**

![Precision-Recall Curve](results/BoxPR_curve.png)

**F1 Curve**

![F1 Curve](results/BoxF1_curve.png)

**Confusion Matrix**

![Confusion Matrix](results/confusion_matrix.png)

**Normalized Confusion Matrix**

![Normalized Confusion Matrix](results/confusion_matrix_normalized.png)

### Raspberry Pi Inference Performance

| Input Resolution | Model-Only FPS |
|---|---:|
| 320 × 320 | 3.33 |
| 480 × 480 | 1.41 |
| 640 × 640 | 0.77 |

At 480 × 480, the complete camera and inference pipeline achieved approximately **1.3–1.44 FPS** during testing.

The actual camera capture rate depends on camera configuration and operating conditions.

### Testing Notes

- The 480 × 480 model was selected for the final deployment.
- Tracking behavior was tested using the live camera.
- The complete hardware and software integration was tested as a working system.

## Safety

**Laser safety is essential.**

The system uses a low-power 5mW laser module. However, even low-power lasers can cause eye injuries under certain conditions.

- Never point the laser toward people's or animals' eyes.
- Never point it toward vehicles, aircraft, or reflective surfaces.
- Keep the system away from faces.
- Do not use the laser as a toy or for unsafe targeting.
- Turn the laser off when the system is not being demonstrated.
- Use the laser only in a controlled environment and follow applicable regulations.
- Handle lithium batteries carefully and avoid short circuits.

## Limitations and Future Improvements

Although AimEye is a completed project, several improvements could be explored:

- Expand the training dataset with more diverse images and backgrounds.
- Improve inference speed using more powerful hardware.
- Add additional calibration and position-feedback mechanisms.
- Improve mechanical precision and long-term stability.
- Explore more efficient object tracking methods.

## Repository Structure

```text
AimEye/
│
├── README.md
├── .gitignore
│
├── ai-model/
│
├── arduino/
│   └── firmware/
│
├── dataset/
│
├── docs/
│
├── hardware/
│   ├── mechanical-design/
│   └── wiring-diagrams/
│
├── media/
│   ├── images/
│   └── videos/
│
├── raspberry-pi/
│   ├── camera/
│   ├── detection/
│   ├── motor-communication/
│   └── tracking/
│
└── results/
```

## Team

**Faculty of Artificial Intelligence — Kafr El-Sheikh National University**

| Team Member | GitHub |
|-------------|--------|-----------------------------------------|

| Mohamed Balegh | Team Leader | [@Mohamed-Bailgh](https://github.com/Mohamed-Bailgh) |

| Ahmed Elaraqy | [@Ahmed50Ai](https://github.com/Ahmed50Ai) |

| Mohamed Hamdy | [@MohamedHamdyAI](https://github.com/MohamedHamdyAI) |

| Mohamed Salah | [@mohamed-salah-AI](https://github.com/mohamed-salah-AI) |

| Ebrahim Elgammal | [@ebrahimelgammal3-rgb](https://github.com/ebrahimelgammal3-rgb) |

| Mohamed Mamdouh | [@7zktz54syd-eng](https://github.com/7zktz54syd-eng) |

| Mohamed Elkarta | [@Mohammed-Elkarta-999](https://github.com/Mohammed-Elkarta-999) |

| Karim El-Lakany | [@karim-el-lakany](https://github.com/karim-el-lakany) |

| Mohamed Ahmed Ramadan | GitHub profile not provided |

## Credits

AimEye was developed using the following technologies and tools:

- [Raspberry Pi](https://www.raspberrypi.com/)
- [Arduino](https://www.arduino.cc/)
- [Ultralytics](https://www.ultralytics.com/)
- [Roboflow](https://roboflow.com/)
- [OpenCV](https://opencv.org/)
- [LiteRT](https://ai.google.dev/edge/litert)
- [AccelStepper](https://www.airspayce.com/mikem/arduino/AccelStepper/)

## License

No open-source license has been selected for this repository yet. Unless a license is added, all rights are reserved by the copyright holder.
