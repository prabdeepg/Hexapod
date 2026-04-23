# Bill of Materials — HexaPod 6-Legged Robot

## CNC-Machined Components (Al 6061-T6)

| # | Part Name | Qty | Material | Process | Tolerance | Cost (ea) |
|---|-----------|-----|----------|---------|-----------|-----------|
| 1 | Body frame plate — top | 1 | Al 6061-T6 | CNC mill | ±0.005" | $28 |
| 2 | Body frame plate — bottom | 1 | Al 6061-T6 | CNC mill | ±0.005" | $28 |
| 3 | Coxa link — right | 3 | Al 6061-T6 | CNC mill | ±0.003" | $18 |
| 4 | Coxa link — left | 3 | Al 6061-T6 | CNC mill | ±0.003" | $18 |
| 5 | Femur link | 6 | Al 6061-T6 | CNC mill | ±0.003" | $22 |
| 6 | Tibia link | 6 | Al 6061-T6 | CNC mill | ±0.003" | $20 |
| 7 | Coxa body mount bracket | 6 | Al 6061-T6 | CNC mill | ±0.003" | $14 |
| **Total machined** | | **26** | | | | **~$340** |

## Actuation

| Part | Qty | Spec | Supplier | Cost (ea) |
|------|-----|------|----------|-----------|
| MG996R servo (metal gear, high torque) | 18 | 10.5 kg·cm @ 6V | Generic | $7.00 |
| Servo extension cable 30cm | 18 | 3-pin JR | — | $0.80 |
| Servo horn (round, 25T) | 18 | 25-tooth spline | — | $0.50 |

## Electronics

| Part | Qty | Spec | Cost (ea) |
|------|-----|------|-----------|
| ESP32 DevKit v1 | 1 | 240MHz dual-core, WiFi+BT | $8 |
| PCA9685 16-channel PWM | 2 | I2C, 12-bit resolution | $7 |
| MPU-6050 IMU | 1 | 6-axis, I2C | $4 |
| Logic level converter 3.3↔5V | 2 | 4-channel | $2 |
| 5V 10A BEC | 1 | From 7.4V LiPo | $8 |

## Power

| Part | Qty | Spec | Cost |
|------|-----|------|------|
| LiPo 7.4V 5000mAh 30C | 1 | XT60 connector | $28 |
| LiPo balance charger | 1 | 2S capable | $20 |
| XT60 connector pair | 2 | Male + female | $2 |

## Hardware & Fasteners

| Part | Qty | Spec | Cost |
|------|-----|------|------|
| M3 × 8mm socket head | 80 | Grade 8.8 | $4 |
| M3 × 12mm socket head | 40 | Grade 8.8 | $3 |
| M3 hex nut | 60 | — | $2 |
| M3 nylon insert locknut | 40 | — | $3 |
| MR128ZZ bearing (8×12×3.5mm) | 18 | ABEC-5 | $1.50 ea |
| M3 brass standoff 10mm | 20 | M3 thread | $0.40 ea |
| Loctite 243 threadlocker | 1 bottle | Medium strength | $8 |
| Silicone rubber foot pad | 6 | Ø12mm × 5mm | $0.80 ea |

## Total Cost Summary

| Category | Cost |
|----------|------|
| CNC-machined parts | $340 |
| Servos + hardware | $190 |
| Electronics | $45 |
| Power system | $55 |
| Fasteners + misc | $55 |
| **TOTAL** | **~$685** |

---
*Note: CNC costs based on local job shop rates. Bulk servo pricing used.*
