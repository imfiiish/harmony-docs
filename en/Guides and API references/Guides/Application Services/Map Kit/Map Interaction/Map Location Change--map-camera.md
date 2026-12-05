---
title: "Map Location Change"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-camera
fileName: map-camera
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Interaction"
updated: "2026-12-02 11:49:08"
---
# Map Location Change

#### Use Cases

The Huawei map's movement functionality is implemented by simulating camera movements. This camera, referred to as the map camera, allows you to control the visible area of a map by changing its position, as shown in the following figures.

This section describes the attributes of the map camera and how to move the camera.

**Figure 1** Screen before camera movement

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/NSdFJBfeQ_-ne8RKNn1z2w/en-us_image_0000002800110496.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE5A2DC7C664558A0FD3620766A151DC1329ECF0AA01FD7855D7683F4FAFCD0D)

**Figure 2** Screen after camera movement

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/oRtXoz7AS5CfXPC7hdcfPA/en-us_image_0000002828550391.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1DED51D80B224C5E583CBADC4AB74FBAB933B7F8323FDC75458A69EFD60727B)

#### API Description

You can call the [moveCamera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#movecamera), [animateCamera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#animatecamera), and [animateCameraStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#animatecamerastatus) methods in the [map](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-module-desc) namespace to implement map camera movement. You can create the input parameter [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) for these methods as described in the following table.

| API | Description |
| --- | --- |
| [zoomTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#zoomto)(zoom: number): [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) | Sets the zoom level of a map. |
| [zoomOut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#zoomout)(): [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) | Zooms out on a map by 1 level. |
| [zoomIn](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#zoomin)(): [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) | Zooms in on a map by 1 level. |
| [zoomBy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#zoomby)(amount: number, focus?: [mapCommon.MapPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappoint)): [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) | Zooms in or out on a map by a specified value with the specified pixel point as the center. |
| [scrollBy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#scrollby)(x: number, y: number): [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) | Moves the map center point by pixel. |
| [newLatLngBounds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#newlatlngbounds)(bounds: [mapCommon.LatLngBounds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlngbounds), padding?: number): [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) | Sets the longitude and latitude ranges of a map, and the padding between the map region and edges. |
| [newLatLngBounds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#newlatlngbounds-1)(bounds: [mapCommon.LatLngBounds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlngbounds), width: number, height: number, padding: number): [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) | Sets the longitude and latitude ranges of a map, the height and width of the longitude and latitude rectangle range, and the padding between the map region and edges. |
| [newLatLngBounds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#newlatlngbounds-2)(bounds: [mapCommon.LatLngBounds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlngbounds), padding: [mapCommon.Padding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#padding)): [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) | Sets the longitude and latitude ranges of a map, and the padding between the map region and four edges. |
| [newLatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#newlatlng)(latLng: [mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng), zoom?: number): [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) | Sets the map center and zoom level. |
| [newCameraPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-functions#newcameraposition)(cameraPosition: [mapCommon.CameraPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#cameraposition)): [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) | Updates the map status. |

#### Development Procedure

#### Moving the Camera

1. Initialize the map and obtain an object of the map operation class [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller). For details, please refer to [Displaying a Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-presenting).
2. Import required modules.
  ```
  import { MapComponent, mapCommon, map } from '@kit.MapKit';
  ```
3. Call the [moveCamera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#movecamera), [animateCamera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#animatecamera), and [animateCameraStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#animatecamerastatus) methods of [MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) to move the map camera.
  You can move the map camera in animation or non-animation mode.
  - When moving the camera in animation mode, you can set the duration of the animation.
  - Camera movement in non-animation mode is transient.
  ```
  // Create a CameraUpdate object.
  let cameraPosition: mapCommon.CameraPosition = {
    target: {
      latitude: 32.0,
      longitude: 118.0
    },
    zoom: 10,
    tilt: 0,
    bearing: 0
  };
  let cameraUpdate = map.newCameraPosition(cameraPosition);
  // Move the map camera in non-animation mode.
  this.mapController.moveCamera(cameraUpdate);
  
  // Move the map camera in animation mode.
  this.mapController.animateCamera(cameraUpdate, 1000);
  
  // Move the map camera in animation mode and return the animation result.
  let animateResult = await this.mapController.animateCameraStatus(cameraUpdate, 1000);
  ```
  **Figure 3** Screen before camera movement
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/RzVJs7qNS5Ki7usXM_LrCA/en-us_image_0000002828670323.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE9DF642D31DFDB0E59FFB908062FFC46BA46E2760927945BE3909FC27169CA7)
  **Figure 4** Screen after camera movement
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/ikTLAEDKTaKHqvdiCzyScg/en-us_image_0000002800270434.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=A82346CAB4A35E3C060D6068F2F976E57B5017D202B095C4FF4EF7CD8C90A6A4)
4. You can also create a [CameraUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-cameraupdate) object using the following methods:
  ```
  // Method 1: Increase the camera zoom level by 1 and retain other attribute settings.
  let cameraUpdate = map.zoomIn();
  
  // Method 2: Decrease the camera zoom level by 1 and retain other attribute settings.
  let cameraUpdate1 = map.zoomOut();
  
  // Method 3: Set the camera zoom level to a specified value and retain other attribute settings.
  let zoom1 = 8.0;
  let cameraUpdate2 = map.zoomTo(zoom1);
  
  // Method 4:
  // a. Increase or decrease the camera zoom level by a specified value.
  // b. Move the camera to the specified center point and increase or decrease the camera zoom level by a specified value.
  // The left vertex of the screen is used as the (0, 0) point. A positive value of positionX indicates that the visible region moves rightwards, while a negative value indicates that the visible region moves leftwards.
  // A positive value of positionY indicates that the visible region moves downwards, while a negative value indicates that the visible region moves upwards.
  let point: mapCommon.MapPoint = {
    positionX: 31,
    positionY: 118
  };
  let amount = 2.0;
  let cameraUpdate3 = map.zoomBy(amount, point);
  
  // Method 5: Set the longitude and latitude of the camera, and map zoom level.
  // a. Specify only the longitude and latitude of the camera to move the center point.
  // b. Specify the longitude and latitude of the camera, and map zoom level. You can call this API to move the camera to the center point and adjust the zoom level.
  let latLng: mapCommon.LatLng = {
    latitude: 31.5,
    longitude: 118.9
  };
  let zoom2 = 10;
  let cameraUpdate4 = map.newLatLng(latLng, zoom2);
  
  // Method 6: Set the visible region of the camera.
  let latLngBounds: mapCommon.LatLngBounds = {
    northeast: {
      latitude: 32.5,
      longitude: 119.9
    },
    southwest: {
      latitude: 31.5,
      longitude: 118.9
    }
  };
  // Set the longitude and latitude ranges of the map, and set the padding between the map region and edges to 5 pixels.
  let cameraUpdate5 = map.newLatLngBounds(latLngBounds, 5);
  // Method 7: Set the visible region of the camera.
  // Set the longitude and latitude ranges of the map. Set the width and height of the rectangular area defined by longitude and latitude to 1000 pixels and 1000 pixels, respectively, and set the padding between the map region and edges to 100 pixels.
  let cameraUpdate6 = map.newLatLngBounds(latLngBounds, 1000, 1000, 100);
  // Method 8: Set the longitude and latitude ranges of the map. Set the padding between the map region and the left, top, right, and bottom edges to 5, 6, 7, and 8 pixels, respectively.
  let paddings: mapCommon.Padding = {
    left:5,
    top: 6,
    right: 7,
    bottom: 8
  };
  let cameraUpdate7 = map.newLatLngBounds(latLngBounds, paddings);
  
  // Method 9: Scroll the camera by specified number of pixels.
  let x = 100.0;
  let y = 100.0;
  let cameraUpdate8 = map.scrollBy(x, y);
  ```

#### Setting the Preferred Minimum and Maximum Camera Zoom Levels

```
// Set the preferred minimum zoom level. The value ranges from 2 to 20.
this.mapController.setMinZoom(6);
// Set the preferred maximum zoom level. The value ranges from 2 to 20.
this.mapController.setMaxZoom(14);
```

#### Setting the Bounds of the Map Camera

Map Kit allows you to set the map camera bounds. You can call the [setLatLngBounds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setlatlngbounds) API to specify [LatLngBounds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlngbounds) to constrain the camera target, preventing it from moving outside the defined area when users pan the map. If this parameter is set to **null**, the map camera bounds will be cleared.

```
let bounds: mapCommon.LatLngBounds = {
  northeast: {
    latitude: 31,
    longitude: 118
  },
  southwest: {
    latitude: 30,
    longitude: 113
  }
};
this.mapController.setLatLngBounds(bounds);
```
