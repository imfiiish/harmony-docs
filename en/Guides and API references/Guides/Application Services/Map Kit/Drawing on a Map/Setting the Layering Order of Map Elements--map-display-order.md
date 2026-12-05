---
title: "Setting the Layering Order of Map Elements"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-display-order
fileName: map-display-order
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Drawing on a Map"
updated: "2026-12-02 11:49:21"
---
# Setting the Layering Order of Map Elements

#### Use Cases

This section describes how to set the layering order of map elements.

Set the display order of map elements from bottom to top, so that later elements will cover earlier ones.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/TmDahTF1R5O9AIfmxBsfZA/en-us_image_0000002828670345.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=77C154F9597863B2787BF87E44EFF3679005B3F53642BF7D191E49CA25433C60)

**Table 1** Layering order of map elements

| Enumeration | Enumerated Value | Description |
| --- | --- | --- |
| OVERLAY | 1 | Overlays, including [MapCircle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcircle), [MapPolygon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolygon), [MapPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline), [MapArc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-maparc), [ImageOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-imageoverlay), and [TraceOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-traceoverlay). |
| POI | 2 | Base map [POI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#poi). |
| CUSTOM_POI | 3 | Overlays that support collision, including the [PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation) and [Bubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-bubble). |
| MARKER | 4 | Markers, including the [Marker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-marker) and [ClusterOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-clusteroverlay). |

#### API Description

The function of setting the layering order of map elements is provided by [MapElementType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapelementtype) and [setDisplayOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setdisplayorder). For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setdisplayorder).

| API | Description |
| --- | --- |
| [mapCommon.MapElementType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapelementtype) | Map element type. |
| [setDisplayOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#setdisplayorder)(types: Array<[mapCommon.MapElementType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#mapelementtype)>): void | Sets the layering order of map elements. |

#### Development Procedure

1. Import required modules.
  ```
  import { mapCommon, map, MapComponent } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  ```
2. Set the layering order of map elements.
  ```
  @Entry
  @Component
  struct MarkerDemo {
    private mapOptions?: mapCommon.MapOptions;
    private mapController?: map.MapComponentController;
    private callback?: AsyncCallback<map.MapComponentController>;
    private mapEventManager?: map.MapEventManager;
    private marker?: map.Marker;
    private bubble?: map.Bubble;
  
    aboutToAppear(): void {
      // Map initialization parameters.
      this.mapOptions = {
        position: {
          target: {
            latitude: 31.984410259206815,
            longitude: 118.26625379397866
          },
          zoom: 10
        }
      };
      this.callback = async (err, mapController) => {
        if (!err) {
          this.mapController = mapController;
          this.mapEventManager = this.mapController.getEventManager();
          // Marker initialization parameters.
          let markerOptions: mapCommon.MarkerOptions = {
            position: {
              latitude: 31.984410259206815,
              longitude: 118.26625379397866
            },
            rotation: 0,
            visible: true,
            zIndex: 0,
            alpha: 1,
            anchorU: 0.5,
            anchorV: 1,
            clickable: true,
            draggable: true,
            flat: false
          };
          // Create a Marker.
          try {
            this.marker = await this.mapController.addMarker(markerOptions);
          } catch (e) {
            console.error(`Failed to create the marker. Code: ${e.code}; message: ${e.message}`);
          }
          let bubbleOptions: mapCommon.BubbleParams = {
            // Bubble position.
            positions: [[{
              latitude: 32.384410259206815,
              longitude: 118.26625379397866
            }]],
            // Set icons. Icons for four directions must be provided and stored in resources/rawfile.
            icons: [
              'speed_limit_10.png',
              'speed_limit_20.png',
              'speed_limit_30.png',
              'speed_limit_40.png'
            ],
            // Set the display attribute of the Bubble. If it is set to true, the Bubble remains visible after collision.
            forceVisible: true,
            // Define the Bubble collision priority. A larger value indicates a lower priority.
            priority: 3,
            // Define the minimum zoom level for Bubble display.
            minZoom: 2,
            // Define the maximum zoom level for Bubble display.
            maxZoom: 20,
            // Define whether the Bubble is visible.
            visible: true,
            // Define the overlay level attribute of the Bubble.
            zIndex: 1
          }
          // Add a Bubble.
          try {
            this.bubble = await this.mapController.addBubble(bubbleOptions);
          } catch (e) {
            console.error(`Failed to create the bubble. Code: ${e.code}; message: ${e.message}`);
          }
          let imageOverlayParams: mapCommon.ImageOverlayParams = {
            // Range of the ImageOverlay.
            bounds: {
              southwest: {
                latitude: 32,
                longitude: 118
              },
              northeast: {
                latitude: 32.4,
                longitude: 118.4
              }
            },
            // Image of the ImageOverlay.
            image: 'icon/icon.png',
            transparency: 0.3,
            zIndex: 101,
            anchorU: 0.5,
            anchorV: 0.5,
            clickable: true,
            visible: true,
            bearing: 0
          };
          // Add an ImageOverlay.
          try {
            await this.mapController?.addImageOverlay(imageOverlayParams);
          } catch (e) {
            console.error(`Failed to create the imageOverlay. Code: ${e.code}; message: ${e.message}`);
          }
  
          // Set the elements in the following order: overlays at the bottom layer, followed by POIs, overlays that support collision, and markers at the topmost.
          let mapElementTypeArr: Array<mapCommon.MapElementType> = [
            mapCommon.MapElementType.OVERLAY,
            mapCommon.MapElementType.POI,
            mapCommon.MapElementType.CUSTOM_POI,
            mapCommon.MapElementType.MARKER];
          this.mapController.setDisplayOrder(mapElementTypeArr);
        } else {
          console.error(`Failed to initialize the map. Code: ${err.code}; message: ${err.message}`);
        }
      }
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
