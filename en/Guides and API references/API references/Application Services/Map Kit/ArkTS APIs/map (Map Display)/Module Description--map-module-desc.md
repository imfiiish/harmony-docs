---
title: "Module Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-module-desc
fileName: map-module-desc
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs > map (Map Display)"
updated: "2026-12-02 11:55:10"
---
# Module Description

Map Kit enables you to render maps, draw various overlays (such as markers, polylines, arcs, polygons, and circles) on maps, add animation effects, handle map interaction events, and update map states.

**Use cases:**

- Embed interactive maps into app UIs.
- Display geographic markers and route information.
- Implement location-based services (LBSs).
- Create indoor map navigation experiences.

#### Key Classes and APIs

#### Core Components

| Class/API | Description |
| --- | --- |
| **[MapComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-mapcomponent)** | Map UI component, which returns **MapComponentController** through a callback. |
| **[MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller)** | Main map controller, which is the primary entry point for all map operations. |
| **[MapEventManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapeventmanager)** | Map event listener manager. |
| **[BaseOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-baseoverlay)** | Base overlay class. All overlays inherit from this class. |

#### Overlays

| Class/API | Description |
| --- | --- |
| **[Marker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-marker)** | Marker. |
| **[MapPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline)** | Polyline. |
| **[MapArc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-maparc)** | Arc. |
| **[MapPolygon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolygon)** | Polygon. |
| **[MapCircle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcircle)** | Circle. |
| **[PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation)** | Point annotation. |
| **[Bubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-bubble)** | Bubble. |
| **[ClusterOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-clusteroverlay)** | Marker clustering. |
| **[ImageOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-imageoverlay)** | Image overlay. |
| **[BuildingOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-buildingoverlay)** | 3D building. |
| **[TraceOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-traceoverlay)** | Dynamic trajectory. |
| **[TileOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-tileoverlay)** | Tile overlay. |
| **[Heatmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-heatmap)** | Heatmap. |
| **[MvtOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mvtoverlay)** | Vector layer. |
| **[FlowFieldOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-flowfieldoverlay)** | Flow field layer. |
| **[MassPointOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-masspointoverlay)** | Massive point layer. |

#### Animations

| Class/API | Description |
| --- | --- |
| **[Animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-animation)** | Base abstract class for animations. |
| **[AlphaAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-alphaanimation)** | Alpha animation. |
| **[RotateAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-rotateanimation)** | Rotation animation. |
| **[ScaleAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-scaleanimation)** | Scale animation. |
| **[TranslateAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-translateanimation)** | Translation animation. |
| **[FontSizeAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-fontsizeanimation)** | Font size animation. |
| **[PlayImageAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-playimageanimation)** | Frame animation. |
| **[AnimationSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-animationset)** | Animation set. |

#### Data Models

| Class/API | Description |
| --- | --- |
| **[MapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapoptions)** | Map initialization parameters. |
| **[LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng)** | Longitude-latitude coordinates. |
| **[CameraPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#cameraposition)** | Camera position status. |
| **[LatLngBounds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlngbounds)** | Longitude-latitude boundary rectangle. |

#### API Combined Usage Guide

#### Map Initialization and Display

To use MapComponent to display a map, perform the following steps.

```
// 1. Import the required module.
import { map, mapCommon, MapComponent } from '@kit.MapKit';

// 2. Create map initialization parameters.
let mapOptions: mapCommon.MapOptions = {
  position: {
    target: { latitude: 39.9, longitude: 116.4 },
    zoom: 10
  }
};

// 3. Define a callback function to obtain MapComponentController.
let mapCallback = async (err, mapController) => {
  if (!err) {
    // After the controller is obtained, it can be used for map display, map interaction, and map drawing.
    let mapController = mapController;
    // Obtain the map event listener manager, which can control all events on the map.
    let mapEventManager = mapController.getEventManager();
  }
};

// 4. Use MapComponent in the UI.
MapComponent({
  mapOptions: mapOptions,
  mapCallback: mapCallback
})
```

#### Overlay Adding Process

```
// 1. Create overlay configuration parameters.
let markerOptions: mapCommon.MarkerOptions = {
  position: { latitude: 39.9, longitude: 116.4 },
  clickable: true,
  title: "Marker Title"
};

// 2. Add an overlay through MapComponentController.
let marker = await mapController.addMarker(markerOptions);

// 3. Perform further operations on the overlay.
marker.setTitle ("New Title");
marker.showInfoWindow();
```

#### Map Animation and Interaction

```
// 1. Obtain MapEventManager.
let mapEventManager = mapController.getEventManager();

// 2. Subscribe to a map event.
mapEventManager.on("mapLoad", () => {
  console.info("Map loaded.");
});

// 3. Create a CameraUpdate object and execute the animation.
let cameraUpdate = map.newCameraPosition({
  target: { latitude: 40.0, longitude: 117.0 },
  zoom: 12
});
mapController.animateCamera(cameraUpdate, 1000);
```

#### Animation Usage

```
// 1. Create an animation instance.
let animation = new map.RotateAnimation(0, 270);

// 2. Configure animation parameters.
animation.setDuration(2000);
animation.setRepeatCount(map.AnimationRepeatMode.RESTART);

// 3. Subscribe to animation events.
animation.on("animationStart", () => {});
animation.on("animationEnd", () => {});

// 4. Apply the animation to the overlay.
marker.setAnimation(animation);
marker.startAnimation();
```
