# Issue Log — HexaPod 6-Legged Robot

## Issue #001 — Leg Seizing Mid-Gait (CRITICAL)

**Date discovered**: Version 1 first test run  
**Severity**: Critical — robot non-functional  
**Status**: ✅ Resolved

### Symptom
Robot walked 3–4 steps then stopped. Joints locked, servo current spiked. Manual movement of femur joint required significant force.

### Root Cause Analysis
Tolerance stack-up across 3 joint interfaces per leg:
- Individual joint clearance: 0.008" (acceptable in isolation)
- Cumulative across 3 joints: 0.024" → 0.61mm of total slop
- Under servo torque, slop translated to angular binding

Confirmed by measurement: femur bore was 0.014" larger than nominal, creating 0.36mm loose fit with ABEC-3 bearing.

### Fix
1. Tightened coxa bore tolerance to ±0.003" (from ±0.008")
2. Upgraded to ABEC-5 bearings (±0.0004" on OD)
3. Recut femur shaft to ±0.001" (ground finish)
4. Applied Loctite 243 to all set screws
5. Reamed housing bores in-situ (final joint, in assembly)

### Verification
All 6 legs pass full rotation test under hand torque. No binding detected. 50+ gait cycles at 3 speeds without seizure.

---

## Issue #002 — Femur Servo Horn Backlash

**Date discovered**: Version 1, hours 20–40  
**Severity**: High — reduced positional accuracy  
**Status**: ✅ Resolved

### Symptom
Foot position drifted ±8mm after 20 hours. Visual inspection showed servo horn rocking on spline.

### Root Cause
Set screw alone insufficient to prevent micro-rotation on spline under oscillating load. Fretting wear between horn bore and servo spline.

### Fix
- Replaced set screws with Loctite 243 (medium strength, allows disassembly)
- Press-fitted custom aluminium horn directly to spline (±0.003" interference fit)
- Loctite 603 (retaining compound) on outer surface

### Verification
No further drift observed over 200 hours.

---

## Issue #003 — Foot Slip on Hard Floors

**Date discovered**: Version 1 demo  
**Severity**: Medium — unstable on smooth surfaces  
**Status**: ✅ Resolved

### Symptom
Robot slipped laterally when turning on smooth concrete or tile. Foot contact was metal-on-floor.

### Root Cause
Tibia tips were flat 6mm Al faces — high contact pressure, no compliance, coefficient of friction ≈ 0.15 (Al on tile).

### Fix
- Bonded 12mm diameter, 5mm thick silicone rubber pads to tibia tips (Loctite 495 CA)
- μ_rubber-on-tile ≈ 0.7
- 5mm compliance absorbs landing impact

### Verification
No slip on tile, concrete, or carpet. Pass.

---

## Issue #004 — IMU Drift During Fast Gait

**Date discovered**: Version 2, gait speed testing  
**Severity**: Medium — orientation error accumulates  
**Status**: ✅ Resolved

### Symptom
After 30s at maximum gait speed, heading error reached 12°. Body tilt estimate diverged under vibration.

### Root Cause
Gyroscope-only integration: drift from bias accumulates (typical 0.5°/min for MPU-6050 in vibration).

### Fix
Implemented complementary filter:
```
angle = 0.98 × (angle + gyro × dt) + 0.02 × accel_angle
```
τ = 0.98/0.02 × dt = 0.98 Hz cutoff. Gyro handles fast motion, accelerometer corrects slow drift.

---

## Issue #005 — Power Brownout Under Full Servo Load

**Date discovered**: Version 1, first full-speed test  
**Severity**: High — system reset  
**Status**: ✅ Resolved

### Symptom
ESP32 reset during fast gait start-up. All servos commanded simultaneously during initialisation.

### Root Cause
18 servos × 1.4A stall = 25.2A peak. Battery internal resistance × peak current → voltage sag below ESP32 minimum (3.0V).

### Fix
1. Staggered servo initialisation: 50ms between each servo
2. Upgraded to 5000mAh 30C LiPo (lower internal resistance at high draw)
3. Added 2× 1000μF 16V capacitors across servo power rail

---

## Issue #006 — Assembly Order Creates Interference

**Date discovered**: Version 1 second build attempt  
**Severity**: Medium — manufacturing issue  
**Status**: ✅ Resolved

### Symptom
Impossible to insert M3 screws at coxa-body interface once femur was attached.

### Root Cause
Assembly sequence not documented. Different builders assembled in different orders, creating access conflicts.

### Fix
- Wrote step-by-step work instructions for all 12 sub-assemblies
- Defined mandatory assembly order: body → coxa mount → coxa → femur → tibia
- Access windows verified in CAD before issuing instructions

### Result
Build time reduced from ~12 hours (with rework) to 4 hours (zero fit issues).

---

## Open Issues

None. All known issues resolved in version 2.

## Future Improvements Identified

| ID | Description | Priority |
|----|-------------|----------|
| F001 | Add foot force sensors for terrain adaptation | Medium |
| F002 | Implement ZMP-based dynamic gait for higher speeds | High |
| F003 | Wireless telemetry for real-time gait state monitoring | Low |
| F004 | Battery management IC with cell balancing | Medium |
