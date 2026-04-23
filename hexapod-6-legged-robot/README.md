# HexaPod — 6-Legged Walking Robot

![Status](https://img.shields.io/badge/Status-Complete-brightgreen)
![Award](https://img.shields.io/badge/Award-National%20%231-orange)
![MTBF](https://img.shields.io/badge/MTBF-650%2B%20hrs-blue)
![Legs](https://img.shields.io/badge/Legs-6-lightgrey)
![DOF](https://img.shields.io/badge/DOF-18-lightgrey)

> **National #1 award — $30K prize.** 18 CNC-machined components. 18 servo axes. Tripod gait with ±5mm positional accuracy across a 500mm workspace. The first version seized mid-gait. The second version ran 650+ hours without a fit issue.

---

## Table of Contents
- [Project Overview](#project-overview)
- [System Architecture](#system-architecture)
- [Mechanical Design](#mechanical-design)
- [Gait Algorithm](#gait-algorithm)
- [Inverse Kinematics](#inverse-kinematics)
- [Calculations](#calculations)
- [Bill of Materials](#bill-of-materials)
- [Issues & Solutions](#issues--solutions)
- [Results](#results)
- [Repository Structure](#repository-structure)
- [How to Run](#how-to-run)

---

## Project Overview

The HexaPod is a 6-legged, 18-DOF autonomous walking robot designed for stable locomotion across uneven terrain. Each leg has 3 degrees of freedom (coxa–femur–tibia), controlled by individual servo motors.

The robot uses a **tripod gait** — legs 1, 3, 5 form Tripod A; legs 2, 4, 6 form Tripod B. At any point, one tripod is in stance (supporting + pushing) while the other swings forward. This ensures a minimum of 3-point ground contact at all times, giving statically stable walking.

### Key Specifications

| Parameter | Value |
|-----------|-------|
| Legs | 6 |
| DOF per leg | 3 (Coxa / Femur / Tibia) |
| Total servo axes | 18 |
| CNC-machined components | 18 |
| Critical fit tolerance | ±0.003" |
| Positional accuracy | ±5mm over 500mm workspace |
| MTBF (v1) | 200 hrs |
| MTBF (v2) | 650+ hrs |
| First-pass acceptance rate | 96% |
| Build time (v2) | 4 hrs, zero fit issues |
| Award | National #1 · $30K prize |

---

## System Architecture

```
┌─────────────────────────────────────────────┐
│              CONTROL SYSTEM                  │
│  ┌──────────┐  ┌──────────┐  ┌───────────┐  │
│  │  Gait    │  │ Inverse  │  │  Servo    │  │
│  │ Planner  │→ │Kinematics│→ │ Driver    │  │
│  └──────────┘  └──────────┘  └───────────┘  │
│         ↑                          ↓         │
│  ┌──────────┐               ┌───────────┐   │
│  │  IMU /   │               │ 18× Servo │   │
│  │ Sensors  │               │  Motors   │   │
│  └──────────┘               └───────────┘   │
└─────────────────────────────────────────────┘
```

### Hardware Stack
- **Microcontroller**: ESP32 / Raspberry Pi
- **Servo driver**: PCA9685 16-channel PWM (×2 boards)
- **Servos**: MG996R (high-torque metal gear)
- **IMU**: MPU-6050 6-axis
- **Power**: 7.4V 5000mAh LiPo
- **Frame material**: 6061-T6 Aluminium (CNC milled)

---

## Mechanical Design

### Leg Configuration
Each leg consists of three links:
- **Coxa**: Hip joint — rotates ±45° about vertical axis
- **Femur**: Thigh joint — rotates ±60° about horizontal axis  
- **Tibia**: Shin joint — rotates ±90° about horizontal axis

### Leg Geometry
```
Body attachment
      │
   [COXA]  L₁ = 52mm
      │
   [FEMUR] L₂ = 85mm
      │
   [TIBIA] L₃ = 110mm
      │
   [FOOT]
```

### Tolerance Philosophy
Version 1 failed due to tolerance stack-up across 3 joints × 6 legs = 18 accumulation points.
A 0.008" error per joint became 0.024" per leg — enough to bind under load.

**Fix**: Tightened critical fits to ±0.003". See `calculations/tolerance-stackup.md`.

---

## Gait Algorithm

See `docs/gait-algorithm.md` for full detail.

### Tripod Gait Summary
```
t=0:    [A: SWING →] [B: STANCE ←]
t=T/2:  [A: STANCE ←] [B: SWING →]
t=T:    repeat
```
- Cycle period: ~1.4s (adjustable)
- Swing phase: 43% of cycle (lift + arc forward + plant)
- Stance phase: 57% of cycle (push body back)
- Intra-tripod ripple delay: 45ms between legs for natural wave motion

---

## Inverse Kinematics

See `code/inverse_kinematics.py` for full solver.

### Analytical IK (3-DOF planar chain)

Given foot target position `(x, y, z)` relative to coxa joint:

```
θ_coxa  = atan2(y, x)

r       = sqrt(x² + y²) - L₁        # horizontal reach from femur
h       = z                           # vertical

D       = (r² + h² - L₂² - L₃²) / (2·L₂·L₃)
θ_tibia = atan2(sqrt(1 - D²), D)     # elbow up/down

θ_femur = atan2(h, r) - atan2(L₃·sin(θ_tibia), L₂ + L₃·cos(θ_tibia))
```

---

## Calculations

| File | Description |
|------|-------------|
| `calculations/inverse-kinematics.md` | Full IK derivation with worked examples |
| `calculations/tolerance-stackup.md` | RSS and worst-case stack-up analysis |
| `calculations/servo-torque.md` | Torque requirements per joint under load |
| `calculations/stability-analysis.md` | Static stability margin calculations |
| `calculations/gait-timing.md` | Swing/stance timing vs speed trade-off |

---

## Bill of Materials

See `bom/BOM.csv` for full parts list with suppliers and costs.

### Summary
| Category | Count | Cost (approx) |
|----------|-------|---------------|
| CNC-machined Al 6061 parts | 18 | $340 |
| MG996R servo motors | 18 | $126 |
| PCA9685 PWM boards | 2 | $14 |
| ESP32 controller | 1 | $8 |
| MPU-6050 IMU | 1 | $4 |
| LiPo battery + BMS | 1 | $35 |
| Hardware (bearings, screws, standoffs) | — | $28 |
| **Total** | | **~$555** |

---

## Issues & Solutions

See `issues/ISSUES.md` for full log.

### Critical Issues Found & Resolved

| # | Issue | Root Cause | Fix |
|---|-------|-----------|-----|
| 1 | Leg seized mid-gait (v1) | 0.008" tolerance error × 3 joints = binding | Tightened fits to ±0.003", recut 3 parts |
| 2 | Femur joint backlash under load | Servo horn slop + loose set screw | Loctite 243 + custom press-fit horn |
| 3 | Foot slip on smooth surfaces | Flat tip, no compliance | Silicone rubber tip bonded to tibia |
| 4 | IMU drift during fast gait | No sensor fusion | Complementary filter (gyro + accel) |
| 5 | Power brownout under full load | All 18 servos peak simultaneously | Staggered servo init + 5000mAh LiPo |

---

## Results

| Metric | v1 | v2 |
|--------|----|----|
| Tolerance stack-up issues | 6 | 0 |
| Build iterations | 3 | 1 |
| First-pass acceptance rate | — | 96% |
| MTBF | 200 hrs | 650+ hrs |
| Positional accuracy | ±15mm | ±5mm |
| Gait stability (uneven terrain) | Poor | Stable |
| Award | — | **National #1 · $30K** |

---

## Repository Structure

```
hexapod-6-legged-robot/
├── README.md
├── ABSTRACT.md
├── docs/
│   ├── design-overview.md
│   ├── gait-algorithm.md
│   ├── mechanical-design.md
│   └── assembly-instructions.md
├── calculations/
│   ├── inverse-kinematics.md
│   ├── tolerance-stackup.md
│   ├── servo-torque.md
│   ├── stability-analysis.md
│   └── gait-timing.md
├── code/
│   ├── inverse_kinematics.py
│   ├── gait_controller.py
│   ├── servo_driver.py
│   ├── stability_monitor.py
│   └── tolerance_calculator.py
├── bom/
│   ├── BOM.md
│   └── BOM.csv
├── issues/
│   └── ISSUES.md
├── results/
│   └── RESULTS.md
└── tests/
    └── ik_test.py
```

---

## How to Run

```bash
# Clone the repo
git clone https://github.com/prabdeepghatora/hexapod-6-legged-robot
cd hexapod-6-legged-robot

# Install dependencies
pip install numpy matplotlib scipy

# Run the IK solver demo
python code/inverse_kinematics.py

# Run gait simulation
python code/gait_controller.py --simulate

# Run tolerance stack-up calculator
python code/tolerance_calculator.py

# Run tests
python -m pytest tests/
```

---

*Designed and built by Prabdeep Singh Ghatora · Mechanical Engineer*  
*[LinkedIn](https://linkedin.com/in/prabdeepghatora) · [Portfolio](https://prabdeepghatora.com)*
