# Tripod Gait Algorithm

## Overview

The tripod gait divides the six legs into two groups of three that operate in alternating phases:

- **Tripod A**: Legs 1 (front-right), 3 (middle-left), 5 (rear-right)
- **Tripod B**: Legs 2 (front-left), 4 (middle-right), 6 (rear-left)

At any instant, one tripod is in **stance phase** (foot on ground, pushing body forward) and the other is in **swing phase** (foot lifted, moving forward to next contact point). This guarantees a minimum 3-point support polygon at all times — the condition for **static stability**.

## Phase Timing

```
Time →        0        T/2        T       3T/2      2T
Tripod A:  [SWING──────][STANCE──────][SWING──────][STANCE──]
Tripod B:  [STANCE──────][SWING──────][STANCE──────][SWING──]
```

Where T = gait period (default 1400ms at walking speed).

## Swing Phase Breakdown (600ms)

| Sub-phase | Duration | Motion |
|-----------|----------|--------|
| Lift | 240ms | Foot raises LIFT mm vertically (easeOutCubic) |
| Arc forward | 190ms | Foot sweeps forward REACH mm (easeInOutSine) |
| Plant | 130ms | Foot descends to ground (easeInCubic) |
| Settle/grip | 50ms | Micro-settle for foot contact confirmation |

## Stance Phase Breakdown (800ms)

| Sub-phase | Duration | Motion |
|-----------|----------|--------|
| Push | 680ms | Foot pushes backward REACH×2 mm (easeInOutSine) |
| Load transfer | 120ms | Hold at rear — transfers weight to other tripod |

## Intra-Tripod Ripple

Rather than lifting all three legs in a tripod simultaneously, a 45ms stagger is applied:
- Leg A1 lifts at t + 0ms
- Leg A3 lifts at t + 45ms
- Leg A5 lifts at t + 90ms

This creates a ripple wave through the tripod — matching observed insect locomotion and reducing peak power draw by ~15%.

## Gait Parameters

| Parameter | Default | Range |
|-----------|---------|-------|
| PERIOD | 1400ms | 800–2500ms |
| LIFT | 34mm | 15–60mm |
| REACH | 24mm | 10–50mm |
| RIPPLE | 45ms | 0–120ms |
| Swing fraction | 43% | 35–50% |

## Stability Criterion

For static stability, the vertical projection of the centre of mass (CoM) must lie within the **support polygon** formed by the stance feet at all times.

For a tripod:
```
Support polygon = triangle connecting the 3 stance foot positions
Stability margin = minimum distance from CoM to any edge of triangle
```

At the HexaPod's geometry:
- CoM assumed at body centre: (0, 0, h_body)
- Typical stability margin: 38mm (at nominal stance width)
- Minimum acceptable: 10mm

## Speed vs Stability Trade-off

Reducing period T increases speed but reduces stability margin:

| Period (ms) | Speed (mm/s) | Stability margin (mm) |
|-------------|-------------|----------------------|
| 2500 | 19 | 52 |
| 1400 | 34 | 38 |
| 1000 | 48 | 22 |
| 800 | 60 | 11 (marginal) |

## Code Reference

See `code/gait_controller.py` for the implementation.
