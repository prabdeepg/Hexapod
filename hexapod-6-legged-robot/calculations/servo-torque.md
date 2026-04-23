# Servo Torque Requirements

## Static Load Analysis

### Body Weight Distribution
- Total robot mass: m = 1.8 kg
- Weight: W = m × g = 1.8 × 9.81 = 17.66 N
- In tripod stance: 3 legs support weight
- Force per stance leg: F_leg = 17.66 / 3 = 5.89 N

### Femur Joint Torque (worst case — leg fully extended horizontal)

```
Moment arm: d = L₂ + L₃ = 85 + 110 = 195 mm = 0.195 m
Torque at femur: τ_femur = F_leg × d = 5.89 × 0.195 = 1.148 N·m = 114.8 N·cm
```

**MG996R stall torque: 10.5 kg·cm = 103 N·cm**  
**At 7.4V: ~12 kg·cm = 118 N·cm** ✓

### Safety Factor
```
SF = τ_servo / τ_required = 118 / 114.8 = 1.03
```

This is marginal. Mitigation:
1. Keep legs partially bent (reduces moment arm to ~120mm)
2. Avoid fully-extended positions during stance

### Tibia Joint Torque

```
Moment arm: d = L₃/2 = 55mm (mid-link for distributed load assumption)
Torque at tibia: τ_tibia = F_leg × 0.055 = 5.89 × 0.055 = 0.324 N·m = 32.4 N·cm
```

MG996R provides 103 N·cm. Safety factor = 3.2 ✓

### Coxa Joint Torque

Coxa resists lateral forces and yaw moments:
```
Lateral force (turning): F_lateral ≈ 0.3 × W = 5.3 N
Moment arm to body: 52mm
τ_coxa = 5.3 × 0.052 = 0.276 N·m = 27.6 N·cm
```

Safety factor at coxa = 103/27.6 = 3.7 ✓

## Dynamic Loading (acceleration)

During gait cycle, peak acceleration ≈ 2g (at swing-to-stance transition):
```
Peak force = m × 2g / 3 = 1.8 × 19.62 / 3 = 11.77 N
Peak femur torque = 11.77 × 0.120 = 1.41 N·m (using 120mm bent arm)
```

MG996R at 7.4V: 118 N·cm = 1.18 N·m  
**Marginal at 2g.** Peak loads are transient (<50ms). Servo thermal capacity handles this.

## Power Budget

| Component | Count | Current (A) | Total (A) |
|-----------|-------|-------------|-----------|
| MG996R (idle) | 18 | 0.01 | 0.18 |
| MG996R (moving) | 9 (one tripod) | 0.35 | 3.15 |
| MG996R (stall, max) | 3 (peak) | 1.40 | 4.20 |
| ESP32 + peripherals | 1 | 0.25 | 0.25 |
| **Total peak** | | | **7.78 A** |

Battery: 7.4V 5000mAh → runtime at average 4A draw: 5000/4000 = **1.25 hrs**
