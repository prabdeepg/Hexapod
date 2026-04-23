#!/usr/bin/env python3
"""
Tolerance Stack-Up Calculator
================================
Worst-case and RSS tolerance analysis for assembly stacks.

Author: Prabdeep Singh Ghatora
"""

import numpy as np
from dataclasses import dataclass, field
from typing import List


@dataclass
class Dimension:
    name: str
    nominal: float     # mm or inches
    tolerance: float   # ± value, same units as nominal
    description: str = ""


@dataclass
class Stack:
    name: str
    dimensions: List[Dimension] = field(default_factory=list)

    def add(self, name, nominal, tolerance, description=""):
        self.dimensions.append(Dimension(name, nominal, tolerance, description))
        return self

    def worst_case(self) -> float:
        return sum(abs(d.tolerance) for d in self.dimensions)

    def rss(self) -> float:
        return np.sqrt(sum(d.tolerance**2 for d in self.dimensions))

    def report(self):
        print(f"\n{'='*60}")
        print(f"Stack: {self.name}")
        print(f"{'='*60}")
        print(f"{'Dimension':<25} {'Nominal':>10} {'±Tol':>10}")
        print(f"{'-'*25} {'-'*10} {'-'*10}")
        for d in self.dimensions:
            print(f"{d.name:<25} {d.nominal:>10.4f} {d.tolerance:>10.4f}  {d.description}")
        print(f"{'-'*25} {'-'*10} {'-'*10}")
        print(f"{'Worst-case total:':<25} {'':>10} {self.worst_case():>10.4f}")
        print(f"{'RSS total:':<25} {'':>10} {self.rss():>10.4f}")
        print(f"{'Safety factor (WC):':<25} {'':>10} {'N/A — set limits separately':>10}")


# ── Define all critical stacks ───────────────────────────────────────────────

# Version 1 stacks
v1_coxa_femur = (Stack("Coxa-Femur Bearing — v1")
    .add("Coxa bore (A)",       12.000, 0.008, "")
    .add("Bearing OD (B)",      12.000, 0.0004, "ABEC-5 bearing")
    .add("Femur shaft (C)",     12.000, 0.003, "")
    .add("Housing bore (D)",    12.020, 0.003, ""))

# Version 2 stacks (tightened)
v2_coxa_femur = (Stack("Coxa-Femur Bearing — v2 (fixed)")
    .add("Coxa bore (A)",       12.000, 0.003, "H7 fit")
    .add("Bearing OD (B)",      12.000, 0.0004, "ABEC-5 bearing")
    .add("Femur shaft (C)",     12.000, 0.001, "ground to tolerance")
    .add("Housing bore (D)",    12.020, 0.001, "reamed in-situ"))

v2_femur_tibia = (Stack("Femur-Tibia Pin — v2")
    .add("Femur pin bore",      8.000, 0.001, "H7")
    .add("Tibia pin OD",        8.000, 0.001, "k6")
    .add("Bearing clearance",   0.000, 0.0004, ""))

v2_servo_horn = (Stack("Servo Horn Interface — v2")
    .add("Servo spline OD",     6.000, 0.002, "")
    .add("Horn bore",           6.000, 0.003, "press fit")
    .add("Set screw offset",    0.000, 0.001, "with Loctite 243"))


if __name__ == '__main__':
    print("HexaPod Tolerance Stack-Up Analysis")
    print("Units: inches (matching original drawings)")
    print()

    stacks = [v1_coxa_femur, v2_coxa_femur, v2_femur_tibia, v2_servo_horn]
    for s in stacks:
        s.report()

    print("\n" + "="*60)
    print("COMPARISON: v1 vs v2 Coxa-Femur")
    print("="*60)
    print(f"v1 Worst-case: {v1_coxa_femur.worst_case():.4f}"  ({v1_coxa_femur.worst_case()*25.4:.3f}mm)")
    print(f"v2 Worst-case: {v2_coxa_femur.worst_case():.4f}"  ({v2_coxa_femur.worst_case()*25.4:.3f}mm)")
    print(f"Improvement:   {(1 - v2_coxa_femur.worst_case()/v1_coxa_femur.worst_case())*100:.1f}% reduction")
    print()
    print(f"Per-leg (3 joints) v1: {3*v1_coxa_femur.worst_case():.4f}" → BIND RISK")
    print(f"Per-leg (3 joints) v2: {3*v2_coxa_femur.worst_case():.4f}" → OK")
