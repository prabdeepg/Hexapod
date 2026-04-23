# Tolerance Stack-Up Analysis

## Background

Version 1 failure: robot seized mid-gait due to binding at femur joints.
Root cause: tolerance accumulation across 3 joints per leg = 6 accumulation points per leg.

## Method — Worst-Case & RSS Analysis

### Worst-Case (WC)

All tolerances accumulate in the same direction:
```
T_total = Σ |tᵢ|
```

### Root Sum Square (RSS)

Statistical method assuming normal distribution of errors:
```
T_rss = sqrt(Σ tᵢ²)
```

## Critical Stack — Coxa-to-Femur Bearing Bore

| Dimension | Nominal | Tolerance | Contribution |
|-----------|---------|-----------|-------------|
| Coxa bore (A) | Ø12.000 | ±0.008" | 0.008" |
| Bearing OD (B) | Ø12.000 | ±0.0004" | 0.0004" |
| Femur shaft (C) | Ø12.000 | ±0.003" | 0.003" |
| Housing bore (D) | Ø12.020 | ±0.003" | 0.003" |

**v1 Worst-case clearance:**
```
WC = 0.008 + 0.0004 + 0.003 + 0.003 = 0.0144" (0.366mm) ← too loose
```

**v1 RSS clearance:**
```
RSS = sqrt(0.008² + 0.0004² + 0.003² + 0.003²) = sqrt(0.0000641 + 0.00000016 + 0.000009 + 0.000009)
    = sqrt(0.0000821) = 0.00906" (0.230mm)
```

### Problem: 0.014" worst-case created up to 0.36mm of joint slop.
### Multiplied across 3 joints: 1.1mm total — enough to cause binding under servo torque.

## Fix — v2 Tolerances

| Dimension | Old Tol | New Tol | Method |
|-----------|---------|---------|--------|
| Coxa bore | ±0.008" | ±0.003" | Tighter bore specification, H7 fit |
| Femur shaft | ±0.003" | ±0.001" | Ground to tolerance, verified with gauge |
| Housing bore | ±0.003" | ±0.001" | Reamed in-situ |

**v2 Worst-case:**
```
WC = 0.003 + 0.0004 + 0.001 + 0.001 = 0.0054" (0.137mm) ← acceptable
```

**v2 RSS:**
```
RSS = sqrt(0.003² + 0.0004² + 0.001² + 0.001²) = sqrt(0.0000091 + 0.00000016 + 0.000001 + 0.000001)
    = sqrt(0.0000121) = 0.00348" (0.088mm)
```

### Per-leg accumulation (3 joints):
```
v1 WC per leg: 3 × 0.014" = 0.042"  → BIND
v2 WC per leg: 3 × 0.005" = 0.015"  → OK
```

## All Six Critical Stacks — Summary

| Stack location | v1 WC | v2 WC | Status |
|---------------|-------|-------|--------|
| Coxa-femur bearing | 0.014" | 0.005" | ✓ Fixed |
| Femur-tibia pin | 0.012" | 0.004" | ✓ Fixed |
| Tibia foot attachment | 0.010" | 0.003" | ✓ Fixed |
| Coxa body mount | 0.009" | 0.004" | ✓ Fixed |
| Servo horn interface | 0.015" | 0.005" | ✓ Fixed |
| Frame plate flatness | 0.008" | 0.003" | ✓ Fixed |

## Fit Classifications Used (ISO)

| Joint | Fit Type | Clearance |
|-------|----------|-----------|
| Bearing outer races | H7/k6 (transition) | 0–0.005mm |
| Shaft running fits | H7/f7 (clearance) | 0.010–0.040mm |
| Press fits (pins) | H7/p6 (interference) | 0.010–0.025mm |
| Servo horns | H7/s6 (force fit) | 0.025–0.050mm |
