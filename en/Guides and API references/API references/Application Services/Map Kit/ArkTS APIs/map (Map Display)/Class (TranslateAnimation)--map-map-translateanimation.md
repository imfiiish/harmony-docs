---
title: "Class (TranslateAnimation)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-translateanimation
fileName: map-map-translateanimation
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs > map (Map Display)"
updated: "2026-12-02 11:55:17"
---
# Class (TranslateAnimation)

#### Modules to Import

```
import { map, mapCommon } from '@kit.MapKit';
```

#### TranslateAnimation

Animation class for controlling movement, which inherits from [Animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-animation).

**Model restriction**: This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

#### constructor

constructor(target: mapCommon.LatLng)

Constructor, which is used to construct an animation instance for movement control.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| target | [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng) | Yes | Latitude and longitude of the movement target position. Invalid values are not processed. |

**Example:**

```
let target: mapCommon.LatLng = {
  latitude: 31,
  longitude: 118
};
let animation: map.TranslateAnimation = new map.TranslateAnimation(target);
```
