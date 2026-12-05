---
title: "Types"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-types
fileName: map-map-types
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs > map (Map Display)"
updated: "2026-12-02 11:55:17"
---
# Types

#### MassPointOverlayCallback

type MassPointOverlayCallback = (massPointOverlay: MassPointOverlay, massPointItem: mapCommon.MassPointItem) => void

Callback that returns no value. It listens for MassPointOverlay tap events.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.0.0(20).

**System capability:** SystemCapability.Map.Core

**Since:** 6.0.0(20)

**Parameters:**

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| massPointOverlay | [MassPointOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-masspointoverlay) | Yes | MassPointOverlay object. |
| massPointItem | [mapCommon.MassPointItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#masspointitem) | Yes | Massive point item. |
