---
title: "Interface (FlowFieldOverlay)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-flowfieldoverlay
fileName: map-map-flowfieldoverlay
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs > map (Map Display)"
updated: "2026-12-02 11:55:17"
---
# Interface (FlowFieldOverlay)

#### Modules to Import

```
import { map, mapCommon } from '@kit.MapKit';
```

#### FlowFieldOverlay

FlowFieldOverlay object. An instance of this type will be returned when the [addFlowFieldOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addflowfieldoverlay) method in the map.[MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) class is called. This API inherits from [BaseOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-baseoverlay).

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.0.0(20).

**System capability:** SystemCapability.Map.Core.EnhancedOverlay

**Since:** 6.0.0(20)

**Example:**

```
let params: mapCommon.FlowFieldOverlayParams = {
  // The value of data must be in JSON format that complies with the GRIB2 specification. Set data by referring to the flow field data format reference.
  data: 'xxx'
};
let fieldOverlay = await mapController.addFlowFieldOverlay(params);
```

#### setStyle

setStyle(style: mapCommon.ParticleStyle): void

Sets the particle style.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.0.0(20).

**System capability:** SystemCapability.Map.Core.EnhancedOverlay

**Since:** 6.0.0(20)

**Parameters:**

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| style | [mapCommon.ParticleStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#particlestyle) | Yes | Particle style. |

**Example:**

```
let style: mapCommon.ParticleStyle = {
  count: 200,
  color: 0xff009575,
  maxSpeed: 60,
  speedFactor: 0.3
};
fieldOverlay.setStyle(style);
```

#### getStyle

getStyle(): mapCommon.ParticleStyle

Obtains the particle style.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.0.0(20).

**System capability:** SystemCapability.Map.Core.EnhancedOverlay

**Since:** 6.0.0(20)

**Returns:**

| Type | Description |
| --- | --- |
| [mapCommon.ParticleStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#particlestyle) | Particle style. |

**Example:**

```
let style: mapCommon.ParticleStyle = fieldOverlay.getStyle();
```
