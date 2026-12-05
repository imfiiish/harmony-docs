---
title: "Interface (MarkerClusterInfo)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-markerclusterinfo
fileName: map-map-markerclusterinfo
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs > map (Map Display)"
updated: "2026-12-02 11:55:17"
---
# Interface (MarkerClusterInfo)

#### Modules to Import

```
import { map, mapCommon } from '@kit.MapKit';
```

#### MarkerClusterInfo

Marker information of a ClusterOverlay. When a user enters the indoor map, a callback is triggered via the [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-clusteroverlay#onclusterclick) method, returning an instance of the [MarkerClusterInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-markerclusterinfo) type.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 5.0.3(15).

**System capability:** SystemCapability.Map.Core

**Since:** 5.0.3(15)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| marker | [Marker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-marker) | No | No | Marker on a ClusterOverlay. |
| clusterItems | Array<[mapCommon.ClusterItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#clusteritem)> | No | No | Array of cluster items. |

**Example:**

```
let clusterItem1: mapCommon.ClusterItem = {
  position: {
    latitude: 31.984,
    longitude: 118.766
  }
};
let clusterItem2: mapCommon.ClusterItem = {
  position: {
    latitude: 31.974,
    longitude: 118.75
  }
};
let array: Array<mapCommon.ClusterItem> = [
  clusterItem1,
  clusterItem2
];
let clusterOverlayParams: mapCommon.ClusterOverlayParams = {
  distance: 40,
  clusterItems: array
};
let clusterOverlay: map.ClusterOverlay = await this.mapController.addClusterOverlay(clusterOverlayParams);
let callback1 = (markerClusterInfo: map.MarkerClusterInfo) => {
  console.info("markerClusterClick", `callback1 markerClusterInfo`);
};
clusterOverlay.on("markerClusterClick", callback1);
```
