# Results — HexaPod 6-Legged Robot

## Competition Results

| Event | Outcome |
|-------|---------|
| National Robotics Competition | **1st Place** |
| Prize | **$30,000** |
| Competing teams | 24 |
| Challenge | Autonomous navigation + payload delivery |

## Engineering Performance

| Metric | Target | v1 Achieved | v2 Achieved |
|--------|--------|------------|------------|
| MTBF | 500 hrs | 200 hrs ❌ | 650+ hrs ✅ |
| Positional accuracy | ±10mm | ±15mm ❌ | ±5mm ✅ |
| Build time (one unit) | < 6 hrs | ~12 hrs ❌ | 4 hrs ✅ |
| First-pass acceptance rate | > 90% | ~40% ❌ | 96% ✅ |
| Gait stability (uneven terrain) | Stable | Unstable ❌ | Stable ✅ |
| Max gait speed | 50 mm/s | 30 mm/s ❌ | 60 mm/s ✅ |
| Slope climbing | 20° | 12° ❌ | 22° ✅ |
| Battery life (walking) | 1 hr | 0.6 hr ❌ | 1.2 hrs ✅ |

## Tolerance Redesign Impact

| Stack location | v1 Worst-case | v2 Worst-case | Improvement |
|---------------|--------------|--------------|-------------|
| Coxa-femur bearing | 0.014" | 0.005" | 64% ↓ |
| Femur-tibia pin | 0.012" | 0.004" | 67% ↓ |
| Tibia foot attachment | 0.010" | 0.003" | 70% ↓ |
| Servo horn interface | 0.015" | 0.005" | 67% ↓ |
| **Per-leg cumulative** | **0.042"** | **0.015"** | **64% ↓** |

## Gait Performance Data

| Gait speed | Period (ms) | Stability margin (mm) | Power (W) |
|-----------|-------------|----------------------|-----------|
| Slow | 2500 | 52 | 18 |
| Walk | 1400 | 38 | 28 |
| Fast | 1000 | 22 | 42 |
| Max tested | 800 | 11 | 58 |

## Reliability Data

- Hours of continuous operation without failure: **650+**
- Number of gait cycles logged: **~1,680,000** (at avg 1.4s/cycle)
- Joint replacements in 650 hrs: **0**
- Servo failures: **1** (Leg 4 tibia, hour 340 — manufacturing defect, not design)
- After servo replacement: continued to 650+ hrs with no further failures

## Build Repeatability

A second unit was built by a different person following v2 work instructions:
- Time: 4.5 hours (vs 4.0 for original — within expected variation)
- Fit issues: 0
- First-power-on functional: Yes
- IK calibration required: Minor (±2° per leg, standard servo calibration)

## Lessons Quantified

| Lesson | Before | After | Value |
|--------|--------|-------|-------|
| Tolerance analysis before parts order | After (v1 failed) | Before (v2) | Saved 3 weeks |
| Assembly work instructions | None | 12 documented steps | Build time −67% |
| FEA + FMEA before build | None | All 24 components | 5 fatigue modes prevented |
