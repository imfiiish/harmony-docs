---
title: "MapCircle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-circle
fileName: map-circle
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Drawing on a Map"
updated: "2026-12-02 11:49:16"
---
# MapCircle

#### Use Cases

This section describes how to draw a MapCircle on a map.

MapCircles are typically used to represent the service coverage area, geofence, or area of influence for a point of interest (POI). By setting a center point and radius, they intuitively display the range within a specific distance around a location.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/G9tX-940QhKqhD_FK2ZU6Q/en-us_image_0000002828670339.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDD20A63A9439AFC62051CBDDF6092255FC8CD29383CD21A780144FE0F037923)

#### API Description

The MapCircle adding function is mainly provided by [MapCircleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapcircleoptions), [addCircle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addcircle), and [MapCircle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcircle). For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcircle).

| API | Description |
| --- | --- |
| [MapCircleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapcircleoptions) | MapCircle parameters. |
| [addCircle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addcircle)(options: [mapCommon.MapCircleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapcircleoptions)): Promise<[MapCircle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcircle)> | Adds a MapCircle to a map. The longitude and latitude of the center and the radius are specified for the MapCircle to indicate the surrounding area of a location. |
| [MapCircle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcircle) | MapCircle. This API supports updating and querying MapCircle attributes. |

#### Development Procedure

1. Import required modules.
  ```
  import { MapComponent, mapCommon, map } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  ```
2. Add a MapCircle. Create initialization parameters in the **callback** method, and create a MapCircle.
  ```
  @Entry
  @Component
  struct MapCircleDemo {
    private mapOptions?: mapCommon.MapOptions;
    private mapController?: map.MapComponentController;
    private callback?: AsyncCallback<map.MapComponentController>;
    private mapCircle?: map.MapCircle;
  
    aboutToAppear(): void {
      // Map initialization parameters.
      this.mapOptions = {
        position: {
          target: {
            latitude: 39.918,
            longitude: 116.397
          },
          zoom: 14
        }
      };
  
      this.callback = async (err, mapController) => {
        if (!err) {
          this.mapController = mapController;
          // MapCircle initialization parameters.
          let mapCircleOptions: mapCommon.MapCircleOptions = {
            center: {
              latitude: 39.918,
              longitude: 116.397
            },
            radius: 500,
            clickable: true,
            fillColor: 0xFFFFC100,
            strokeColor: 0xFFFF0000,
            strokeWidth: 10,
            visible: true,
            zIndex: 15
          }
          // Create a MapCircle.
          try {
            this.mapCircle = await this.mapController.addCircle(mapCircleOptions);
          } catch (e) {
            console.error(`Failed to create the mapCircle. Code: ${e.code}; message: ${e.message}`);
          }
        } else {
          console.error(`Failed to initialize the map. Code: ${err.code}; message: ${err.message}`);
        }
      };
    }
  
    build() {
      Stack() {
        Column() {
          MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
        }.width('100%')
      }.height('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/AlRCJ7ViT1GmlLlPU7N1ag/en-us_image_0000002800270450.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=2653308C57BF559099D288FD41646B7C8F3F5F62BC0CC708ADA0BF0C97BC1358)
