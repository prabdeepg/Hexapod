# Abstract — HexaPod 6-Legged Walking Robot

## Project Summary

This project documents the complete mechanical design, analysis, and iterative development of a 6-legged, 18-DOF autonomous walking robot (HexaPod). The robot implements a biologically-inspired tripod gait algorithm, achieving stable locomotion across irregular terrain with ±5mm positional accuracy over a 500mm workspace.

## Problem Statement

Legged locomotion offers significant advantages over wheeled robots in unstructured terrain — the ability to step over obstacles, adapt foot placement independently, and maintain stability on slopes. However, achieving reliable, repeatable motion in a CNC-machined, servo-driven platform requires tight dimensional control and a well-validated kinematic model.

## Methodology

1. **Kinematic modelling**: Developed a full analytical inverse kinematics solver for the 3-DOF coxa–femur–tibia leg chain using geometric decomposition. Validated against numerical methods (Jacobian pseudoinverse).

2. **Tolerance analysis**: Performed worst-case and RSS tolerance stack-up across all 18 machined components. Identified six critical accumulation paths causing binding in version 1. Critical fits tightened from ±0.008" to ±0.003".

3. **FEA / FMEA**: Structural FEA on all 24 structural components. FMEA across 18 assembly interfaces. Found and eliminated 5 long-term fatigue failure modes before physical build.

4. **Gait implementation**: Implemented tripod gait with configurable swing/stance ratio, intra-tripod ripple delay (45ms), and real-time stability monitoring via IMU.

5. **Validation**: 650+ hours of continuous operation without a fit or kinematic failure. Repeatability verified across 50+ gait cycles at 3 gait speeds.

## Key Results

- **National #1 Award** — robotics competition, $30K prize
- MTBF improved from **200 hrs → 650+ hrs** through tolerance redesign
- First-pass acceptance rate: **96%** on version 2 build
- Build time: **4 hours** with zero fit issues (vs. 3 iterations on v1)
- Positional foot accuracy: **±5mm** over 500mm workspace

## Significance

The primary engineering contribution is the systematic application of tolerance stack-up analysis to a multi-axis articulated mechanism — demonstrating that kinematic failure in servo-driven robots is frequently a manufacturing accuracy problem, not a design or control problem. The second build worked first time because the first build was instrumented to find the root cause.

---
*Author: Prabdeep Singh Ghatora*  
*Discipline: Mechanical Engineering — Robotics, CNC Fabrication, GD&T*
