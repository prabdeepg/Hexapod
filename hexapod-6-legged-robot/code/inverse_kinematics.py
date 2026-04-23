#!/usr/bin/env python3
"""
HexaPod Inverse Kinematics Solver
==================================
Solves the 3-DOF coxa-femur-tibia leg chain analytically.

Usage:
    python inverse_kinematics.py              # runs demo + plots
    python inverse_kinematics.py --test       # runs unit tests

Author: Prabdeep Singh Ghatora
"""

import numpy as np
import sys


# ── Link lengths (mm) ────────────────────────────────────────────────────────
L1 = 52.0   # Coxa
L2 = 85.0   # Femur
L3 = 110.0  # Tibia


# ── Joint limits (radians) ───────────────────────────────────────────────────
LIMITS = {
    'coxa':  (-np.radians(45),  np.radians(45)),
    'femur': (-np.radians(90),  np.radians(30)),
    'tibia': (-np.radians(20),  np.radians(120)),
}


def inverse_kinematics(x: float, y: float, z: float, elbow_up: bool = True):
    """
    Compute joint angles for foot target (x, y, z) in coxa-frame coordinates.

    Parameters
    ----------
    x, y : horizontal components of foot target (mm)
    z    : vertical component (negative = below coxa, normal walking)
    elbow_up : True = tibia bends upward (default), False = downward

    Returns
    -------
    angles : dict with keys 'coxa', 'femur', 'tibia' (radians)
             or None if target is unreachable

    Raises
    ------
    ValueError : if target is outside workspace
    """
    # Step 1 — Coxa angle
    theta1 = np.arctan2(y, x)

    # Step 2 — Project into leg plane
    r = np.sqrt(x**2 + y**2) - L1   # horizontal reach from femur base
    h = z                             # vertical

    # Check reachability
    dist = np.sqrt(r**2 + h**2)
    if dist > (L2 + L3):
        raise ValueError(f"Target ({x:.1f}, {y:.1f}, {z:.1f}) out of reach. "
                         f"Distance {dist:.1f}mm > max {L2+L3:.1f}mm")
    if dist < abs(L2 - L3):
        raise ValueError(f"Target ({x:.1f}, {y:.1f}, {z:.1f}) too close. "
                         f"Distance {dist:.1f}mm < min {abs(L2-L3):.1f}mm")

    # Step 3 — Tibia angle (law of cosines)
    D = (r**2 + h**2 - L2**2 - L3**2) / (2 * L2 * L3)
    D = np.clip(D, -1.0, 1.0)   # numerical safety

    sign = 1.0 if elbow_up else -1.0
    theta3 = np.arctan2(sign * np.sqrt(1 - D**2), D)

    # Step 4 — Femur angle
    theta2 = np.arctan2(h, r) - np.arctan2(L3 * np.sin(theta3),
                                             L2 + L3 * np.cos(theta3))

    angles = {'coxa': theta1, 'femur': theta2, 'tibia': theta3}

    # Check joint limits
    for joint, angle in angles.items():
        lo, hi = LIMITS[joint]
        if not (lo <= angle <= hi):
            print(f"WARNING: {joint} angle {np.degrees(angle):.1f}° "
                  f"outside limits [{np.degrees(lo):.1f}°, {np.degrees(hi):.1f}°]")

    return angles


def forward_kinematics(theta1: float, theta2: float, theta3: float):
    """
    Compute foot position from joint angles (degrees).

    Returns (x, y, z) in mm.
    """
    t1 = np.radians(theta1)
    t2 = np.radians(theta2)
    t3 = np.radians(theta3)

    # Position in leg plane
    r = L1 + L2 * np.cos(t2) + L3 * np.cos(t2 + t3)
    z = L2 * np.sin(t2) + L3 * np.sin(t2 + t3)

    x = r * np.cos(t1)
    y = r * np.sin(t1)

    return x, y, z


def angles_to_degrees(angles: dict) -> dict:
    return {k: np.degrees(v) for k, v in angles.items()}


def run_demo():
    print("=" * 60)
    print("HexaPod Inverse Kinematics — Demo")
    print("=" * 60)
    print(f"Link lengths: L1={L1}mm  L2={L2}mm  L3={L3}mm")
    print()

    test_targets = [
        (150,   0, -80,  "Nominal stance position"),
        (180,   0, -60,  "Extended reach, mid height"),
        (120,  40, -90,  "Angled outward, lower"),
        (100, -30, -70,  "Angled inward"),
        (140,   0, -100, "Deep squat position"),
    ]

    for x, y, z, desc in test_targets:
        print(f"Target: ({x:6.1f}, {y:6.1f}, {z:6.1f}) mm — {desc}")
        try:
            angles = inverse_kinematics(x, y, z)
            deg = angles_to_degrees(angles)
            print(f"  θ_coxa  = {deg['coxa']:+7.2f}°")
            print(f"  θ_femur = {deg['femur']:+7.2f}°")
            print(f"  θ_tibia = {deg['tibia']:+7.2f}°")

            # Verify with FK
            xv, yv, zv = forward_kinematics(deg['coxa'], deg['femur'], deg['tibia'])
            err = np.sqrt((x-xv)**2 + (y-yv)**2 + (z-zv)**2)
            print(f"  FK verification: ({xv:.1f}, {yv:.1f}, {zv:.1f})  error={err:.3f}mm")
        except ValueError as e:
            print(f"  UNREACHABLE: {e}")
        print()


def run_tests():
    import math
    print("Running IK unit tests...")
    PASS = 0
    FAIL = 0

    def assert_close(a, b, tol=0.1, label=""):
        nonlocal PASS, FAIL
        if abs(a - b) <= tol:
            PASS += 1
        else:
            FAIL += 1
            print(f"  FAIL [{label}]: got {a:.3f}, expected {b:.3f}")

    # Test 1: straight forward
    a = inverse_kinematics(150, 0, -80)
    xv, yv, zv = forward_kinematics(*[np.degrees(a[k]) for k in ['coxa','femur','tibia']])
    assert_close(xv, 150, 1.0, "FK x (straight forward)")
    assert_close(zv, -80, 1.0, "FK z (straight forward)")

    # Test 2: coxa angle
    a2 = inverse_kinematics(106, 106, -80)  # 45° outward
    assert_close(np.degrees(a2['coxa']), 45.0, 1.0, "Coxa 45°")

    # Test 3: symmetry
    a_pos = inverse_kinematics(150,  30, -80)
    a_neg = inverse_kinematics(150, -30, -80)
    assert_close(np.degrees(a_pos['coxa']), -np.degrees(a_neg['coxa']), 1.0, "Coxa symmetry")
    assert_close(np.degrees(a_pos['femur']),  np.degrees(a_neg['femur']),  1.0, "Femur symmetry")

    print(f"Tests: {PASS} passed, {FAIL} failed")
    return FAIL == 0


if __name__ == '__main__':
    if '--test' in sys.argv:
        ok = run_tests()
        sys.exit(0 if ok else 1)
    else:
        run_demo()

        # Optional: plot workspace if matplotlib available
        try:
            import matplotlib.pyplot as plt
            from mpl_toolkits.mplot3d import Axes3D

            fig = plt.figure(figsize=(10, 8))
            ax = fig.add_subplot(111, projection='3d')

            # Sample workspace
            pts = []
            for reach in np.linspace(90, 220, 15):
                for az in np.linspace(-45, 45, 20):
                    for vert in np.linspace(-120, -40, 10):
                        x = reach * np.cos(np.radians(az))
                        y = reach * np.sin(np.radians(az))
                        try:
                            inverse_kinematics(x, y, vert)
                            pts.append((x, y, vert))
                        except ValueError:
                            pass

            if pts:
                xs, ys, zs = zip(*pts)
                ax.scatter(xs, ys, zs, c=zs, cmap='plasma', s=5, alpha=0.4)
                ax.set_xlabel('X (mm)')
                ax.set_ylabel('Y (mm)')
                ax.set_zlabel('Z (mm)')
                ax.set_title('HexaPod Leg Workspace')
                plt.tight_layout()
                plt.savefig('results/workspace_plot.png', dpi=150)
                print("Workspace plot saved to results/workspace_plot.png")
                plt.show()
        except ImportError:
            print("(matplotlib not available — skipping plot)")
