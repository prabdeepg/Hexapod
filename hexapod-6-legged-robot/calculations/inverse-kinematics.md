# Inverse Kinematics — Derivation & Worked Examples

## Coordinate System

- Origin at coxa joint
- x-axis: forward (direction of leg reach)
- y-axis: lateral (outward from body)
- z-axis: upward

## Link Lengths

| Link | Symbol | Length |
|------|--------|--------|
| Coxa | L₁ | 52 mm |
| Femur | L₂ | 85 mm |
| Tibia | L₃ | 110 mm |

## Analytical Solution

### Step 1 — Coxa angle (θ₁)

The coxa rotates about the vertical (z) axis to point the leg toward the target foot position (x, y, z):

```
θ₁ = atan2(y, x)
```

### Step 2 — Project into the leg plane

After rotating by θ₁, the problem reduces to a 2-DOF planar chain (femur + tibia) reaching target (r, z):

```
r = sqrt(x² + y²) - L₁       [horizontal reach beyond coxa]
h = z                          [vertical height of foot target]
```

### Step 3 — Tibia angle (θ₃)

Using the law of cosines for the triangle formed by femur, tibia, and the line from femur base to foot:

```
D = (r² + h² - L₂² - L₃²) / (2 · L₂ · L₃)

θ₃ = atan2( sqrt(1 - D²), D )    [elbow-up configuration]
θ₃ = atan2(-sqrt(1 - D²), D )    [elbow-down configuration]
```

**Note**: D must satisfy -1 ≤ D ≤ 1. If |D| > 1, the target is out of reach.

### Step 4 — Femur angle (θ₂)

```
θ₂ = atan2(h, r) - atan2(L₃ · sin(θ₃), L₂ + L₃ · cos(θ₃))
```

### Summary

```
θ₁ = atan2(y, x)
D  = (r² + h² - L₂² - L₃²) / (2·L₂·L₃)      where r = sqrt(x²+y²) - L₁, h = z
θ₃ = atan2(sqrt(1-D²), D)
θ₂ = atan2(h, r) - atan2(L₃·sin(θ₃), L₂+L₃·cos(θ₃))
```

## Worked Example

### Target foot position: (150, 0, -80) mm

```
Step 1: θ₁ = atan2(0, 150) = 0.000 rad = 0.0°

Step 2: r = sqrt(150² + 0²) - 52 = 150 - 52 = 98 mm
         h = -80 mm

Step 3: D = (98² + (-80)² - 85² - 110²) / (2 × 85 × 110)
           = (9604 + 6400 - 7225 - 12100) / 18700
           = -3321 / 18700
           = -0.1776

         θ₃ = atan2(sqrt(1 - 0.03155), -0.1776)
            = atan2(0.9840, -0.1776)
            = 1.749 rad = 100.2°

Step 4: θ₂ = atan2(-80, 98) - atan2(110 × sin(1.749), 85 + 110 × cos(1.749))
           = atan2(-80, 98) - atan2(108.4, 85 + (-19.6))
           = atan2(-80, 98) - atan2(108.4, 65.4)
           = -0.684 rad - 1.023 rad
           = -1.707 rad = -97.8°
```

### Result: θ₁=0.0°, θ₂=-97.8°, θ₃=100.2°

### Verification (forward kinematics)
```
x = (L₁ + L₂·cos(θ₂) + L₃·cos(θ₂+θ₃)) · cos(θ₁)
  = (52 + 85·cos(-97.8°) + 110·cos(-97.8°+100.2°)) · cos(0°)
  = (52 + 85·(-0.135) + 110·cos(2.4°)) · 1
  = (52 - 11.5 + 109.9)
  = 150.4 mm ✓ (≈150mm, error from rounding)

z = L₂·sin(θ₂) + L₃·sin(θ₂+θ₃)
  = 85·sin(-97.8°) + 110·sin(2.4°)
  = 85·(-0.991) + 110·(0.042)
  = -84.2 + 4.6 = -79.6 mm ✓
```

## Joint Limits

| Joint | Min | Max |
|-------|-----|-----|
| Coxa (θ₁) | -45° | +45° |
| Femur (θ₂) | -90° | +30° |
| Tibia (θ₃) | -20° | +120° |

## Workspace Analysis

Maximum reach (legs fully extended, horizontal):
```
R_max = L₁ + L₂ + L₃ = 52 + 85 + 110 = 247 mm
```

Minimum reach (legs folded):
```
R_min ≈ L₁ + |L₂ - L₃| = 52 + 25 = 77 mm
```

Working range used in gait: 90–180mm from body centre.
