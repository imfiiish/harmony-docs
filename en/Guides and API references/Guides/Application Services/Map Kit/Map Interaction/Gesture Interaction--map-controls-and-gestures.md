---
title: "Gesture Interaction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-controls-and-gestures
fileName: map-controls-and-gestures
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Interaction"
updated: "2026-12-02 11:48:43"
---
# Gesture Interaction

#### Use Cases

This section describes how to use map gestures.

Map Kit provides multiple gestures for users to interact with maps. For example, pinch with two fingers to zoom in or out on the map, drag with one finger to pan the map view, rotate with two fingers to change the map orientation, and slide up or down with two fingers to adjust the map view angle. These gestures are enabled by default. You can use APIs provided by the [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) class to disable some of the gestures.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/rAcRJzsTTEOelJEj3JxOjw/en-us_image_0000002800270432.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B0E6059D86D665B3113809F96FFBE8187EC54AE7F43A856955E3190D19729A5)

#### API Description

The following table lists the map gesture APIs. Gestures can be enabled or disabled in either of the following ways:

- During map initialization, set whether to enable gestures in the initialization parameter [MapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapoptions). For details, please refer to [Displaying a Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-presenting).
- Call the **set** method provided by [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) to enable or disable related gestures.

| API | Description |
| --- | --- |
| [setZoomGesturesEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setzoomgesturesenabled)(enabled: boolean): void | Sets whether to enable zoom gestures. The default value is **true**. |
| [setScrollGesturesEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setscrollgesturesenabled)(enabled: boolean): void | Sets whether to enable scroll gestures. The default value is **true**. |
| [setRotateGesturesEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setrotategesturesenabled)(enabled: boolean): void | Sets whether to enable rotation gestures. The default value is **true**. |
| [setTiltGesturesEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#settiltgesturesenabled)(enabled: boolean): void | Sets whether to enable tilt gestures. The default value is **true**. |
| [setAllGesturesEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setallgesturesenabled)(enabled: boolean): void | Sets whether to enable gestures. The default value is **true**. |

#### Development Procedure

Obtain a **mapController** object during map initialization. For details about the map initialization function, please refer to [Displaying a Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-presenting).

#### Map Interaction Gestures

You can use a **mapController** object to enable or disable relevant map gestures.

**Zoom gestures:**

A user can pinch two fingers to zoom in or out on the map.

```
this.mapController.setZoomGesturesEnabled(true);
```

**Scroll gestures:**

A user can drag the map to move it.

```
this.mapController.setScrollGesturesEnabled(true);
```

**Rotation gestures:**

A user can rotate the map by placing two fingers on it and rotating.

```
this.mapController.setRotateGesturesEnabled(true);
```

**Tilt gestures:**

A user can tilt the map by sliding two fingers up and down on the map.

```
this.mapController.setTiltGesturesEnabled(true);
```

**Enabling or disabling all gestures:**

Call the [setAllGesturesEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setallgesturesenabled) method to enable or disable all gestures.

```
// Disable all gestures.
this.mapController.setAllGesturesEnabled(false);
```
