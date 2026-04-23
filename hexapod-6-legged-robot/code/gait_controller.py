#!/usr/bin/env python3
"""
HexaPod Tripod Gait Controller
================================
Generates per-leg foot trajectories for tripod gait.
Can run in simulation mode (--simulate) to print/plot trajectories.

Author: Prabdeep Singh Ghatora
"""

import numpy as np
import time
import sys
from inverse_kinematics import inverse_kinematics, L1, L2, L3


# ── Gait parameters ──────────────────────────────────────────────────────────
PERIOD   = 1.4      # s — full gait cycle
LIFT     = 34.0     # mm — foot lift height during swing
REACH    = 24.0     # mm — foot forward/back reach
RIPPLE   = 0.045    # s — intra-tripod stagger
DT       = 0.02     # s — control loop timestep (50 Hz)


# ── Leg groups ───────────────────────────────────────────────────────────────
# Tripod A: legs 1 (FR), 3 (ML), 5 (RR)
# Tripod B: legs 2 (FL), 4 (MR), 6 (RL)
TRIPOD_A = [0, 2, 4]   # zero-indexed
TRIPOD_B = [1, 3, 5]

# Body geometry — attachment offsets from centre (mm)
# (x_fwd, y_lat, z_down) for legs 1-6 in order
LEG_OFFSETS = np.array([
    [ 90,  60, 0],   # 1 FR
    [ 90, -60, 0],   # 2 FL
    [  0,  95, 0],   # 3 MR
    [  0, -95, 0],   # 4 ML
    [-90,  60, 0],   # 5 RR
    [-90, -60, 0],   # 6 RL
], dtype=float)

# Nominal foot positions relative to leg attachment (mm)
NOMINAL_FOOT = np.array([90, 0, -80], dtype=float)


def ease_in_out_sine(t: float) -> float:
    """Smooth interpolation 0→1 with easeInOutSine."""
    return -(np.cos(np.pi * t) - 1) / 2


def ease_out_cubic(t: float) -> float:
    return 1 - (1 - t)**3


def ease_in_cubic(t: float) -> float:
    return t**3


def leg_phase(leg_idx: int, t: float) -> float:
    """
    Return phase [0, 1) for leg at global time t.
    Phase=0 → start of swing. Phase=0.43 → start of stance.
    """
    # Tripod B starts half-cycle offset
    base_offset = 0.0 if leg_idx in TRIPOD_A else 0.5

    # Intra-tripod ripple: 45ms between legs within same tripod
    if leg_idx in TRIPOD_A:
        ripple_offset = RIPPLE * TRIPOD_A.index(leg_idx) / PERIOD
    else:
        ripple_offset = RIPPLE * TRIPOD_B.index(leg_idx) / PERIOD

    phase = ((t / PERIOD) + base_offset + ripple_offset) % 1.0
    return phase


def foot_position(leg_idx: int, t: float) -> np.ndarray:
    """
    Compute foot target position (relative to leg attachment) at time t.
    """
    phase = leg_phase(leg_idx, t)
    SWING_FRAC = 0.43

    foot = NOMINAL_FOOT.copy()

    if phase < SWING_FRAC:
        # SWING PHASE — lift and arc forward
        p = phase / SWING_FRAC    # 0→1 within swing

        # Sub-phases: lift(0.4), arc(0.3), plant(0.2), settle(0.1)
        if p < 0.40:
            pp = p / 0.40
            foot[0] += REACH * 0.35 * ease_out_cubic(pp)
            foot[2] -= LIFT * ease_out_cubic(pp)
        elif p < 0.70:
            pp = (p - 0.40) / 0.30
            foot[0] += REACH * (0.35 + 0.65 * ease_in_out_sine(pp))
            foot[2] -= LIFT * (1.0 - 0.80 * pp)
        elif p < 0.90:
            pp = (p - 0.70) / 0.20
            foot[0] += REACH
            foot[2] -= LIFT * (0.20 - 0.22 * ease_in_cubic(pp))
        else:
            pp = (p - 0.90) / 0.10
            foot[0] += REACH
            foot[2] -= LIFT * max(0, -0.02 + 0.02 * pp)

    else:
        # STANCE PHASE — push backward
        p = (phase - SWING_FRAC) / (1.0 - SWING_FRAC)  # 0→1 within stance

        if p < 0.85:
            pp = p / 0.85
            foot[0] += REACH - 2 * REACH * ease_in_out_sine(pp)
        else:
            foot[0] -= REACH

    return foot


def generate_trajectory(duration: float = 4.2):
    """Generate foot trajectories for all 6 legs over duration (s)."""
    times = np.arange(0, duration, DT)
    trajectories = np.zeros((6, len(times), 3))

    for i in range(6):
        for j, t in enumerate(times):
            trajectories[i, j] = foot_position(i, t)

    return times, trajectories


def print_state(t: float):
    """Print current joint angles for all legs."""
    print(f"
t = {t:.2f}s")
    for i in range(6):
        pos = foot_position(i, t)
        phase = leg_phase(i, t)
        stance = "SWING" if phase < 0.43 else "STANCE"
        try:
            angles = inverse_kinematics(pos[0], pos[1], pos[2])
            print(f"  Leg {i+1} [{stance:6s}]: foot={pos}  "
                  f"θ=({np.degrees(angles['coxa']):+.1f}°, "
                  f"{np.degrees(angles['femur']):+.1f}°, "
                  f"{np.degrees(angles['tibia']):+.1f}°)")
        except ValueError as e:
            print(f"  Leg {i+1}: IK error — {e}")


def simulate():
    """Run gait simulation and plot trajectories."""
    print("HexaPod Gait Simulation")
    print(f"Period={PERIOD}s  Lift={LIFT}mm  Reach={REACH}mm  Ripple={RIPPLE*1000:.0f}ms")
    print()

    # Print states at key time points
    for t in [0, 0.35, 0.70, 1.05, 1.40]:
        print_state(t)

    # Try to plot
    try:
        import matplotlib.pyplot as plt

        times, traj = generate_trajectory(duration=PERIOD * 3)

        fig, axes = plt.subplots(3, 1, figsize=(12, 10))
        colors_A = ['#FF5C00', '#FF8C40', '#FFB380']
        colors_B = ['#22c55e', '#4ade80', '#86efac']

        labels = ['Leg 1 (FR/A)', 'Leg 2 (FL/B)', 'Leg 3 (MR/A)',
                  'Leg 4 (ML/B)', 'Leg 5 (RR/A)', 'Leg 6 (RL/B)']

        for i in range(6):
            col = colors_A[i//2] if i in TRIPOD_A else colors_B[i//2]
            ls = '-' if i in TRIPOD_A else '--'
            axes[0].plot(times, traj[i, :, 0], color=col, ls=ls, label=labels[i], lw=1.5)
            axes[1].plot(times, traj[i, :, 1], color=col, ls=ls, lw=1.5)
            axes[2].plot(times, traj[i, :, 2], color=col, ls=ls, lw=1.5)

        axes[0].set_ylabel('X — Forward/Back (mm)')
        axes[1].set_ylabel('Y — Lateral (mm)')
        axes[2].set_ylabel('Z — Vertical (mm)')
        axes[2].set_xlabel('Time (s)')
        axes[0].legend(loc='upper right', fontsize=8, ncol=3)
        for ax in axes:
            ax.grid(True, alpha=0.3)
            ax.axhline(0, color='white', alpha=0.2, lw=0.8)

        plt.suptitle('HexaPod Tripod Gait — Foot Trajectories', fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.savefig('../results/gait_trajectory.png', dpi=150)
        print("\nTrajectory plot saved to results/gait_trajectory.png")
        plt.show()

    except ImportError:
        print("(matplotlib not available — skipping plot)")


if __name__ == '__main__':
    simulate()
