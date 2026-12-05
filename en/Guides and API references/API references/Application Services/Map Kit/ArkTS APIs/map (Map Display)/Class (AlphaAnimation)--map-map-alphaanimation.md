---
title: "Class (AlphaAnimation)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-alphaanimation
fileName: map-map-alphaanimation
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs > map (Map Display)"
updated: "2026-12-02 11:55:17"
---
# Class (AlphaAnimation)

#### Modules to Import

```
import { map } from '@kit.MapKit';
```

#### AlphaAnimation

Animation class for controlling the transparency, which inherits from [Animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-animation).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

#### constructor

constructor(fromAlpha: number, toAlpha: number)

Constructor, which is used to construct an animation instance for transparency control.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters**

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| fromAlpha | number | Yes | Initial transparency. The value ranges from 0 (completely transparent) to 1 (opaque). Invalid values are not processed. |
| toAlpha | number | Yes | Target transparency. The value ranges from 0 (completely transparent) to 1 (opaque). Invalid values are not processed. |

**Example:**

```
let animation: map.AlphaAnimation = new map.AlphaAnimation(0.2, 1);
```
