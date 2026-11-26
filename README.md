# Vision-Guided Ball Tracking and Laser Pointing Robot

A standalone computer vision robot that searches for a spherical object,
tracks it in real time, and points a low-power laser at it.

## Idea
- Camera + OpenCV detect spherical objects (circle detection).
- Pan-tilt servos keep the target centered.
- If no target is visible, the robot scans its surroundings.
- Optional: select a target color (HSV filtering) if time allows.

## Hardware
- Raspberry Pi (3 B+ / 4)
- USB camera
- 2x MG90S servos + PCA9685 driver
- Low-power laser module (under 5mW)
- Power bank

## Team
- [Name 1] - @github-username
- [Name 2] - @github-username

## Status
Work in progress.
