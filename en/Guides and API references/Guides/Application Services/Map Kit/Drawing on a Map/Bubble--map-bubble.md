---
title: "Bubble"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-bubble
fileName: map-bubble
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Drawing on a Map"
updated: "2026-12-02 11:49:19"
---
# Bubble

#### Use Cases

This section describes how to add a Bubble to a specified position on a map.

You can use Bubbles to show speed and congestion information at a specified location on a road. This function allows you to:

- Set icons for four directions. (The icons must have the same height and width.)
- Set the icon collision rule.
- Set the candidate coordinates segment for a Bubble, so that the Bubble can be displayed on the optimal position on the road after calculation.
- Set the icon animation.
- Add tap events.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/uuIfW-krRPKTSFpk1dx4-g/en-us_image_0000002800110516.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=A211ED17043DE8F26487192D986B784DB01DE8BB63FFB00DE021FCE0B70704C4)

#### API Description

The Bubble adding function is mainly provided by [BubbleParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#bubbleparams), [addBubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addbubble), and [Bubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-bubble). For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-bubble).

| API | Description |
| --- | --- |
| [BubbleParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#bubbleparams) | Bubble parameters. |
| [addBubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addbubble)(params: [mapCommon.BubbleParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#bubbleparams)): Promise<[Bubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-bubble)> | Adds a Bubble to a map. |
| [Bubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-bubble) | Bubble. This API supports updating and querying Bubble attributes. |

#### Development Procedure

#### Adding a Bubble

1. Import required modules.
  ```
  import { MapComponent, mapCommon, map } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  ```
2. Add a Bubble. Create initialization parameters in the **callback** method, and create a Bubble.
  ```
  @Entry
  @Component
  struct BubbleDemo {
    private mapOptions?: mapCommon.MapOptions;
    private mapController?: map.MapComponentController;
    private callback?: AsyncCallback<map.MapComponentController>;
    private bubble?: map.Bubble;
  
    aboutToAppear(): void {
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
          let bubbleOptions: mapCommon.BubbleParams = {
            // Bubble position.
            positions: [[{
              latitude: 39.918,
              longitude: 116.397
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
  
          // Add a bubble.
          try {
            this.bubble = await this.mapController.addBubble(bubbleOptions);
          } catch (e) {
            console.error(`Failed to create the bubble. Code: ${e.code}; message: ${e.message}`);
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/dF-UEkW6R1iL4cX3xMJrGg/en-us_image_0000002828550411.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DA7BCC862D7DA3D474B8CDA9AB5E6AEDEA6628ED289600C058D301D4319FC81)

#### Setting a Listener for Bubble Tap Events

```
let callback = (bubble: map.Bubble) => {
  console.info("bubbleClick", `callback bubble = ${bubble.getId()}`);
};
this.mapController?.on("bubbleClick", callback);
```

#### Setting an Animation for a Bubble

[Bubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-bubble) calls [setAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-basepriorityoverlay#setanimation) to set the animation.

[Bubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-bubble) calls [startAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-basepriorityoverlay#startanimation) to start the animation.

```
let animation: map.ScaleAnimation = new map.ScaleAnimation(1, 3, 1, 3);
// Set the duration for a single animation cycle.
animation.setDuration(3000);
// Set a listener for animation start events.
let callbackStart = () => {
  console.info("animationStart", `callback`);
};
animation.on("animationStart", callbackStart);
// Set a listener for animation end events.
let callbackEnd = () => {
  console.info("animationEnd", `callback`);
};
animation.on("animationEnd", callbackEnd);
// Set the end state of the animation.
animation.setFillMode(map.AnimationFillMode.BACKWARDS);
// Set the animation replay mode.
animation.setRepeatMode(map.AnimationRepeatMode.REVERSE);
// Set an animation interpolator.
animation.setInterpolator(Curve.Linear);
// Set the number of times the animation is replayed.
animation.setRepeatCount(100);
this.bubble.setAnimation(animation);
this.bubble.startAnimation();
```
