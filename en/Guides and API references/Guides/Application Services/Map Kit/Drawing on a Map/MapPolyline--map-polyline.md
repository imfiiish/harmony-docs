---
title: "MapPolyline"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-polyline
fileName: map-polyline
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Drawing on a Map"
updated: "2026-12-02 11:48:44"
---
# MapPolyline

#### Use Cases

This section describes how to draw a MapPolyline on a map, and set the segment colors, enable gradient, and draw the texture for the MapPolyline.

A MapPolyline is mainly used to display various navigation routes such as walking, driving, and cycling routes. It can also record and display users' workout trajectories and historical routes. It is also widely used in scenarios such as region boundary marking, distance measurement, utility network layout, and activity route visualization.

Starting from 5.0.3(15), the function of drawing the texture for the MapPolyline is supported. Starting from 26.0.0, the function of adding text to the MapPolyline is supported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/9IuIRF7qRciB82nhaSzEPg/en-us_image_0000002800110504.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=463ABCAB60DB350B9AE662DDCA319DE14478CE2E875527FC6FF5252E1C0719E8)

#### API Description

The MapPolyline adding function is mainly provided by [MapPolylineOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappolylineoptions), [addPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolyline), and [MapPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline). For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline).

| API | Description |
| --- | --- |
| [MapPolylineOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappolylineoptions) | MapPolyline parameters. |
| [addPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolyline)(options: [mapCommon.MapPolylineOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappolylineoptions)): Promise<[MapPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline)> | Adds a MapPolyline on a map. |
| [MapPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline) | MapPolyline. This API supports updating and querying MapPolyline attributes. |

#### Development Procedure

#### Adding a MapPolyline

1. Import required modules.
  ```
  import { MapComponent, mapCommon, map } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  ```
2. Add a MapPolyline. Create initialization parameters in the **callback** method, and create a [MapPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline).
  ```
  @Entry
  @Component
  struct MapPolylineDemo {
    // ...
    private mapOptions?: mapCommon.MapOptions;
    private mapController?: map.MapComponentController;
    private callback?: AsyncCallback<map.MapComponentController>;
    private mapPolyline?: map.MapPolyline;
  
    aboutToAppear(): void {
      // Map initialization parameters.
      this.mapOptions = {
        position: {
          target: {
            latitude: 31.98,
            longitude: 118.78
          },
          zoom: 14
        }
      };
      this.callback = async (err, mapController) => {
        if (!err) {
          this.mapController = mapController;
  
          // MapPolyline initialization parameters.
          let polylineOption: mapCommon.MapPolylineOptions = {
            points: [
              { longitude: 118.78, latitude: 31.975 },
              { longitude: 118.78, latitude: 31.982 },
              { longitude: 118.79, latitude: 31.985 }
            ],
            clickable: true,
            startCap: mapCommon.CapStyle.BUTT,
            endCap: mapCommon.CapStyle.BUTT,
            geodesic: false,
            jointType: mapCommon.JointType.BEVEL,
            visible: true,
            width: 10,
            zIndex: 10,
            gradient: false
          }
          // Create a MapPolyline.
          try {
            this.mapPolyline = await this.mapController.addPolyline(polylineOption);
          } catch (e) {
            console.error(`Failed to create the mapPolyline. Code: ${e.code}; message: ${e.message}`);
          }
        } else {
          console.error(`Failed to initialize the map. Code: ${err.code}; message: ${err.message}`);
        }
      };
    }
  
    build() {
      // ...
        Stack() {
          Column() {
            MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
          }.width('100%')
        }.height('100%')
  
        // ...
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/4e2tSsghQVSlnRCuZnz9ug/en-us_image_0000002828550399.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC167824FAE9C7C1B4091FAC5B30FD3778AB446C718320B2F6D4DF352394DD8A)

#### Setting the Colors of MapPolyline Segments

Method 1: During MapPolyline creation, set the color values of the MapPolyline segments through the **colors** attribute in [MapPolylineOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappolylineoptions).

```
let polylineOption: mapCommon.MapPolylineOptions = {
  points: [
    { longitude: 118.78, latitude: 31.975 },
    { longitude: 118.78, latitude: 31.982 },
    { longitude: 118.79, latitude: 31.985 }
  ],
  clickable: true,
  startCap: mapCommon.CapStyle.BUTT,
  endCap: mapCommon.CapStyle.BUTT,
  geodesic: false,
  jointType: mapCommon.JointType.BEVEL,
  visible: true,
  width: 10,
  zIndex: 10,
  // Set the color.
  colors: [0xffffff00, 0xff000000],
  gradient: false
};
```

Method 2: Call the [setColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline#setcolors)() method of [MapPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline).

```
let colors = [0xffffff00, 0xff000000];
this.mapPolyline.setColors(colors);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/uWph8PbcRiirIU5xNtCt9Q/en-us_image_0000002828670331.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=883B846010F78E0082CCC9C1BDAFCB5D53E3685442D637534CA4CC0687AABAE7)

#### Enabling Gradient for a MapPolyline

Method 1: Set the **gradient** attribute of [MapPolylineOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappolylineoptions) to **true**.

```
let polylineOption: mapCommon.MapPolylineOptions = {
  points: [
    { longitude: 118.78, latitude: 31.975 },
    { longitude: 118.78, latitude: 31.982 },
    { longitude: 118.79, latitude: 31.985 }
  ],
  clickable: true,
  startCap: mapCommon.CapStyle.BUTT,
  endCap: mapCommon.CapStyle.BUTT,
  geodesic: false,
  jointType: mapCommon.JointType.BEVEL,
  visible: true,
  width: 10,
  zIndex: 10,
  colors: [0xffffff00, 0xff000000],
  // Enable gradient for the MapPolyline.
  gradient: true
};
```

Method 2: Call the [setGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline#setgradient)() method of [MapPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline).

```
this.mapPolyline.setGradient(true);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/GvmwXYc2TpuqpaaDHjSoDw/en-us_image_0000002800270442.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=990947EABA74A5AB404C370664890B593F453C1AEE13C3BD4654EF1B5B71EFF4)

#### Drawing Texture

Method 1: During MapPolyline creation, set the **customTexture** attribute of [MapPolylineOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappolylineoptions).

```
let polylineOption: mapCommon.MapPolylineOptions = {
  points: [
    { latitude: 32.220750, longitude: 118.788765 },
    { latitude: 32.120750, longitude: 118.788765 },
    { latitude: 32.020750, longitude: 118.788765 },
    { latitude: 31.920750, longitude: 118.788765 },
    { latitude: 31.820750, longitude: 118.788765 }
  ],
  clickable: true,
  jointType: mapCommon.JointType.DEFAULT,
  width: 20,
  // The icon must be stored in the resources/rawfile directory.
  customTexture: 'icon/naviline_arrow.png'
}
```

Method 2: Call the [setCustomTexture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline#setcustomtexture) method of [MapPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline).

```
await this.mapPolyline.setCustomTexture('icon/naviline_arrow.png');
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/Vz_ToYZ6Tw6sZmXDdSNuQA/en-us_image_0000002800110506.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E24BDC74F22773C09AC51E2F7D26C7518EF63752F1F23ECF88FDB470ED2191C)

#### Setting Textures for Segments of a MapPolyline

You can set the MapPolyline segment textures through the **customTextures** and **customTextureIndexes** attributes of [MapPolylineOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappolylineoptions) during MapPolyline creation.

```
import { image } from '@kit.ImageKit';

// ...
// Store images in an array.
let customTextures: (ResourceStr | image.PixelMap)[] = [];
// Icons are stored in resources/rawfile. The passed value icon/img.png indicates the relative path of the icon file within resources/rawfile.
customTextures.push('icon/img.png');
customTextures.push('icon/img_1.png');
let cusIndexNumber: number[] = [];
// The length of the cusIndexNumber array must be the same as the number of MapPolyline points. The array element content corresponds to the subscripts of customTextures. Images are stored from the second element in the array.
cusIndexNumber.push(0, 0, 1);
// MapPolyline initialization parameters.
let polylineOption: mapCommon.MapPolylineOptions = {
  points: [
    { longitude: 118.78, latitude: 31.975 },
    { longitude: 118.78, latitude: 31.982 },
    { longitude: 118.79, latitude: 31.985 }
  ],
  clickable: true,
  startCap: mapCommon.CapStyle.BUTT,
  endCap: mapCommon.CapStyle.BUTT,
  jointType: mapCommon.JointType.BEVEL,
  width: 30,
  // The icon must be stored in the resources/rawfile directory.
  customTextures: customTextures,
  customTextureIndexes: cusIndexNumber
};
let mapPolyline = await this.mapController.addPolyline(polylineOption);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/zWqUmyw9RqqCSq9wuB2LxQ/en-us_image_0000002828550401.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A1C1F7F3DD0917570B0C538A4C1DE3B6798D25BF2A42D141F18ED08A9829953)

#### Adding Text to a MapPolyline

After creating a MapPolyline object, you can call the [addLineText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline#addlinetext) method of [MapPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline) to add text to the MapPolyline, and call the [removeLineText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline#removelinetext) method to remove the text from the MapPolyline.

```
// Add text to a MapPolyline.
let textLine: mapCommon.LineText = {
  lineNames: ['First text segment', 'Second text segment'],
  lineNameIndexes: [0, 1, 1, 2],
  nameOnRight: false,
  color: 0xFF000000,
  fontSize: 15,
  strokeColor: 0xFFFFFFFF,
  fontStyle: 0
};
this.mapPolyline.addLineText(textLine);
// ...

// Remove the text from the MapPolyline.
this.mapPolyline.removeLineText();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/ceKNtJZDSlKxylV9FZg41w/en-us_image_0000002828670333.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BFE428DA1C44AE8EED99DDF2A1047F4441CBE8024D276F8914230533F908BE0)
