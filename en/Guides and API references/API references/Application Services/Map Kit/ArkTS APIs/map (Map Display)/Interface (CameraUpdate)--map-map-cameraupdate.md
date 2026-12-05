---
title: "Interface (CameraUpdate)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate
fileName: map-map-cameraupdate
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs > map (Map Display)"
updated: "2026-12-02 11:55:16"
---
# Interface (CameraUpdate)

#### Modules to Import

```
import { map, mapCommon } from '@kit.MapKit';
```

#### CameraUpdate

Defines camera movement parameters. For details about how to create a CameraUpdate object, see functions such as [newCameraPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#newcameraposition), [newLatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#newlatlng), and [newLatLngBounds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#newlatlngbounds). For details about how to obtain the map controller class mapController, see [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#mapcomponentcontroller).

**Model restriction**: This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Example:**

```
let target: mapCommon.LatLng = {
  latitude: 39.9,
  longitude: 116.4
};
let cameraPosition: mapCommon.CameraPosition = {
  target: target,
  zoom: 10
};
// Create a CameraUpdate object.
let cameraUpdate: map.CameraUpdate = map.newCameraPosition(cameraPosition);
// Move the camera.
this.mapController.moveCamera(cameraUpdate);
```
