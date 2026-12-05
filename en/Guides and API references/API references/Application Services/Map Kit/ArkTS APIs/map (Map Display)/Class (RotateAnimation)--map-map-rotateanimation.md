---
title: "Class (RotateAnimation)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-rotateanimation
fileName: map-map-rotateanimation
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs > map (Map Display)"
updated: "2026-12-02 11:55:17"
---
# Class (RotateAnimation)

#### Modules to Import

```
import { map } from '@kit.MapKit';
```

#### RotateAnimation

Animation class for controlling rotation, which inherits from [Animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-animation).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

#### constructor

constructor(fromDegree: number, toDegree: number)

Constructor, which is used to construct an animation instance for rotation control.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| fromDegree | number | Yes | Start angle, in degrees. The value range is [0, 360]. For a value out of the range, the nearest boundary value is used. |
| toDegree | number | Yes | Target angle, in degrees. The value range is [0, 360]. For a value out of the range, the nearest boundary value is used. |

**Example:**

```
let animation: map.RotateAnimation = new map.RotateAnimation(15, 150);
```
