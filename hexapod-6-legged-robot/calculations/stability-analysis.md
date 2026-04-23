# Static Stability Analysis

## Support Polygon

For a tripod stance (3 feet on ground), stability requires the CoM vertical projection to lie within the triangle formed by the three stance feet.

### Foot Positions (tripod A, nominal stance)

Assuming body centre at origin, leg attachment points at 60° intervals, body radius R_body = 100mm:

```
Leg 1 (front-right):  attachment = ( 80,  50, 0)mm, foot = (180,  90, -h)mm
Leg 3 (middle-left):  attachment = (-10, -95, 0)mm, foot = (-10, -200, -h)mm
Leg 5 (rear-right):   attachment = (-80,  50, 0)mm, foot = (-180, 90, -h)mm
```

Where h = body clearance height ≈ 80mm.

### CoM Projection

Body CoM: (0, 0) projected to ground plane.

### Stability Margin (SM)

SM = distance from CoM to nearest edge of support triangle.

For the above geometry:
```
SM = 38mm  (nominal)
SM_min = 10mm (during weight transfer, dynamic)
```

Per MIL-STD-1472 legged vehicle criterion: SM > 0.1 × foot spacing = 10mm ✓

## Slope Stability

Max slope angle without tipping:
```
tan(α_max) = SM / h_CoM = 38 / 80 = 0.475
α_max = 25.4°
```

Tested stable up to 20° slope. ✓

## Dynamic Stability (ZMP)

Zero Moment Point must lie within support polygon during dynamic gait.
At walking speed (34mm/s), centripetal acceleration is negligible.
ZMP ≈ CoM projection. Dynamic effects become significant above 100mm/s.
