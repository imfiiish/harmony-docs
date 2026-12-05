---
title: "MapPolygon"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-polygon
fileName: map-polygon
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Drawing on a Map"
updated: "2026-12-02 11:49:13"
---
# MapPolygon

#### Use Cases

This section describes how to draw a MapPolygon on a map.

A MapPolygon is used to identify closed areas such as communities, schools, and business districts, and display the boundaries of administrative regions such as provinces, cities, and districts/counties.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/R1e-FenkRjyK3BTQj0V4MA/en-us_image_0000002800110512.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=B78EF7E8976CB28C9C4319DC9E5050E4DE0B01101ED600300368B6C8A2752C9F)

#### API Description

The MapPolygon adding function is mainly provided by [MapPolygonOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappolygonoptions), [addPolygon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolygon), and [MapPolygon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolygon). For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolygon).

| API | Description |
| --- | --- |
| [MapPolygonOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappolygonoptions) | MapPolygon parameters. |
| [addPolygon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolygon)(options: [mapCommon.MapPolygonOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mappolygonoptions)): Promise<[MapPolygon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolygon)> | Adds a MapPolygon to a map. |
| [MapPolygon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolygon) | MapPolygon. This API supports updating and querying MapPolygon attributes. |

#### Development Procedure

1. Import required modules.
  ```
  import { MapComponent, mapCommon, map } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  ```
2. Add a MapPolygon. Create initialization parameters in the **callback** method, and create a MapPolygon.
  ```
  @Entry
  @Component
  struct MapPolygonDemo {
    // ...
    private mapOptions?: mapCommon.MapOptions;
    private mapController?: map.MapComponentController;
    private callback?: AsyncCallback<map.MapComponentController>;
    private mapPolygon?: map.MapPolygon;
  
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
          // MapPolygon initialization parameters.
          let polygonOptions: mapCommon.MapPolygonOptions = {
            points: [
              { longitude: 118.78, latitude: 31.975 },
              { longitude: 118.78, latitude: 31.985 },
              { longitude: 118.79, latitude: 31.985 },
              { longitude: 118.79, latitude: 31.975 }
            ],
            clickable: true,
            fillColor: 0xff00DE00,
            geodesic: false,
            strokeColor: 0xff000000,
            jointType: mapCommon.JointType.DEFAULT,
            strokeWidth: 10,
            visible: true,
            zIndex: 10
          }
          // Create a MapPolygon.
          try {
            this.mapPolygon = await this.mapController.addPolygon(polygonOptions);
          } catch (e) {
            console.error(`Failed to create the mapPolygon. Code: ${e.code}; message: ${e.message}`);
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/sgJMG6SsQIaOgrULqZ7czg/en-us_image_0000002828550407.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=996F5968C76901BA312EC6A477C64C89B9F110283EF30BFAB8598D862287FF36)
