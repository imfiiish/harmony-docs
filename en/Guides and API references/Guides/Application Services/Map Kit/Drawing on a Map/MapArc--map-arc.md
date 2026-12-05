---
title: "MapArc"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-arc
fileName: map-arc
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Drawing on a Map"
updated: "2026-12-02 11:49:09"
---
# MapArc

#### Use Cases

This section describes how to draw a MapArc on a map and use the [MapArcParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#maparcparams) class to set MapArc parameters such as its position, width, and color.

MapArcs are mainly used to display travel routes of airplanes and ships, intuitively present curved trajectories, and indicate turning directions at intersections.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/lrcmO0dGTri5OhPauD-y4w/en-us_image_0000002828670337.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=9937A2F2491BAA7EDA212A21CFB3BCD621C3AB4D3FFDE3C8027A20E9F4189DDC)

#### API Description

The MapArc adding function is mainly provided by [MapArcParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#maparcparams), [addArc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addarc), and [MapArc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-maparc). For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-maparc).

| API | Description |
| --- | --- |
| [MapArcParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#maparcparams) | MapArc parameters. |
| [addArc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addarc)(params: [mapCommon.MapArcParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#maparcparams)): [MapArc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-maparc) | Adds a MapArc. |
| [MapArc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-maparc) | MapArc. This API supports updating and querying MapArc attributes. |

#### Development Procedure

#### Adding a MapArc

1. Import required modules.
  ```
  import { map, mapCommon, MapComponent } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  ```
2. Add a MapArc. Create initialization parameters in the **callback** method, and create a MapArc.
  ```
  @Entry
  @Component
  struct MapArcDemo {
    private TAG = "OHMapSDK_MapArcDemo";
    private mapOptions?: mapCommon.MapOptions;
    private mapController?: map.MapComponentController;
    private callback?: AsyncCallback<map.MapComponentController>;
    private mapArc?: map.MapArc;
  
    aboutToAppear(): void {
      this.mapOptions = {
        position: {
          target: {
            latitude: 34.757975,
            longitude: 113.665412
          },
          zoom: 6
        }
      }
  
      this.callback = async (err, mapController) => {
        if (!err) {
          this.mapController = mapController;
          if (!this.mapController) {
            console.error(this.TAG, "mapController is null");
            return;
          }
          // Set MapArc parameters.
          let mapArcParams: mapCommon.MapArcParams = {
            // Coordinates of the MapArc start point.
            startPoint: {
              latitude: 39.913138,
              longitude: 116.415112
            },
            // Coordinates of the MapArc end point.
            endPoint: {
              latitude: 28.239473,
              longitude: 112.954094
            },
            // Coordinates of the MapArc midpoint.
            centerPoint: {
              latitude: 33.86970399048567,
              longitude: 112.08633528544145
            },
            width: 10,
            color: 0xffff0000,
            visible: true,
            zIndex: 100
          };
          // Add a MapArc.
          try {
            this.mapArc = await this.mapController.addArc(mapArcParams);
          } catch (e) {
            console.error(`Failed to create the mapArc. Code: ${e.code}; message: ${e.message}`);
          }
        } else {
          console.error(`Failed to initialize the map. Code: ${err.code}; message: ${err.message}`);
        }
      }
    }
  
    build() {
      Stack() {
        Column() {
          MapComponent({
            mapOptions: this.mapOptions,
            mapCallback: this.callback
          })
            .width('100%')
            .height('100%');
        }.width('100%')
      }.height('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/SQE6Z1DkRhmaQCxSl0e1Rg/en-us_image_0000002800270448.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB8713E080C5546B5193348C0600B50BD6FE1349EB87DC822476E7B683DFA041)
