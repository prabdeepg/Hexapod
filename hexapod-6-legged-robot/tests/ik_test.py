#!/usr/bin/env python3
"""Unit tests for the IK solver."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code'))

import numpy as np
import pytest
from inverse_kinematics import inverse_kinematics, forward_kinematics, L1, L2, L3


def ik_fk_error(x, y, z):
    angles = inverse_kinematics(x, y, z)
    xv, yv, zv = forward_kinematics(
        np.degrees(angles['coxa']),
        np.degrees(angles['femur']),
        np.degrees(angles['tibia'])
    )
    return np.sqrt((x-xv)**2 + (y-yv)**2 + (z-zv)**2)


def test_nominal_stance():
    err = ik_fk_error(150, 0, -80)
    assert err < 1.0, f"IK error too large: {err:.3f}mm"

def test_extended_reach():
    err = ik_fk_error(180, 0, -60)
    assert err < 1.0

def test_angled_lateral():
    err = ik_fk_error(120, 40, -90)
    assert err < 1.0

def test_coxa_45_degrees():
    angles = inverse_kinematics(106.1, 106.1, -80)
    assert abs(np.degrees(angles['coxa']) - 45.0) < 1.5

def test_out_of_reach():
    with pytest.raises(ValueError):
        inverse_kinematics(300, 0, 0)  # beyond L2+L3 = 195mm from femur

def test_symmetry():
    a_pos = inverse_kinematics(150,  30, -80)
    a_neg = inverse_kinematics(150, -30, -80)
    assert abs(np.degrees(a_pos['coxa']) + np.degrees(a_neg['coxa'])) < 0.5
    assert abs(np.degrees(a_pos['femur']) - np.degrees(a_neg['femur'])) < 0.5

def test_workspace_boundary_near():
    # Just inside max reach
    err = ik_fk_error(240, 0, -5)  # nearly max horizontal
    assert err < 2.0

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
