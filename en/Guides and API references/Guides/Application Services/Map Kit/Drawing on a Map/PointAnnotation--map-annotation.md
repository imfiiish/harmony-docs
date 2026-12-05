---
title: "PointAnnotation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-annotation
fileName: map-annotation
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Drawing on a Map"
updated: "2026-12-02 11:49:18"
---
# PointAnnotation

#### Use Cases

This section describes how to add PointAnnotations to a map to identify locations such as stores and buildings, and provide location details in information windows.

This function allows you to:

- Set icons, texts, and collision rules.
- Add tap events.

A [PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation) has a default style and can be customized. The following describes some basic functions. For details about other functions, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/8WuoJhenQC-4J9kYosNPdQ/en-us_image_0000002800110514.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=232C7A2551D55C5A435C0933F887BDEA436D34D9A24A56ECF9012F9B1B228FDE)

#### API Description

The PointAnnotation adding function is mainly provided by [PointAnnotationParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#pointannotationparams), [addPointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpointannotation), [PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation), [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapeventmanager#onpointannotationclick), and [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapeventmanager#offpointannotationclick). For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation).

| API | Description |
| --- | --- |
| [PointAnnotationParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#pointannotationparams) | PointAnnotation parameters. |
| [addPointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpointannotation)(params: [mapCommon.PointAnnotationParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#pointannotationparams)): Promise<[PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation)> | Adds a PointAnnotation to a map. |
| [PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation) | PointAnnotation. This API supports updating and querying PointAnnotation attributes. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapeventmanager#onpointannotationclick)(type: 'pointAnnotationClick', callback: Callback<[PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation)>): void | Sets a listener for PointAnnotation tap events. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapeventmanager#offpointannotationclick)(type: 'pointAnnotationClick', callback?: Callback<[PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation)>): void | Cancels listening for PointAnnotation tap events. |

#### Development Procedure

#### Adding a PointAnnotation

1. Import required modules.
  ```
  import { MapComponent, mapCommon, map } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  ```
2. Add a PointAnnotation. Create initialization parameters in the **callback** method, and create a PointAnnotation.
  ```
  @Entry
  @Component
  struct PointAnnotationDemo {
    private mapOptions?: mapCommon.MapOptions;
    private mapController?: map.MapComponentController;
    private callback?: AsyncCallback<map.MapComponentController>;
    private mapEventManager?: map.MapEventManager;
    private pointAnnotation?: map.PointAnnotation;
    aboutToAppear(): void {
      this.mapOptions = {
        position: {
          target: {
            latitude: 32.020750,
            longitude: 118.788765
          },
          zoom: 14
        }
      };
      this.callback = async (err, mapController) => {
        if (!err) {
          this.mapController = mapController;
          this.mapEventManager = this.mapController.getEventManager();
          let pointAnnotationOptions: mapCommon.PointAnnotationParams = {
            // Define the anchor for the icon of a PointAnnotation.
            position: {
              latitude: 32.020750,
              longitude: 118.788765
            },
            // Define whether to support deduplication when the PointAnnotation name is the same as a map POI name.
            repeatable: true,
            // Define the collision rule of the PointAnnotation.
            collisionRule: mapCommon.CollisionRule.NAME,
            // Define PointAnnotation titles. The minimum length of the array is 1 and the maximum length is 3.
            titles: [{
              // Define the title content.
              content: "Nanjing Confucius Temple",
              // Define the title text color.
              color: 0xFF000000,
              // Define the title text font size.
              fontSize: 15,
              // Define the title stroke color.
              strokeColor: 0xFFFFFFFF,
              // Define the title stroke width.
              strokeWidth: 2,
              // Define the title text font style.
              fontStyle: mapCommon.FontStyle.ITALIC
            }],
            // Set an icon for the PointAnnotation. The icon is stored in resources/rawfile.
            icon: "",
            // Define whether to display the icon for the PointAnnotation.
            showIcon: true,
            // Define the horizontal position of the anchor of the PointAnnotation.
            anchorU: 0.5,
            // Define the vertical position of the anchor of the PointAnnotation.
            anchorV: 1,
            // Set the display attribute of the PointAnnotation. If it is set to true, the PointAnnotation remains visible after collision.
            forceVisible: false,
            // Define the collision priority. A larger value indicates a lower priority.
            priority: 3,
            // Define the minimum zoom level for PointAnnotation display.
            minZoom: 2,
            // Define the maximum zoom level for PointAnnotation display.
            maxZoom: 20,
            // Define whether the PointAnnotation is visible.
            visible: true,
            // Define the overlay level attribute of the PointAnnotation.
            zIndex: 10
          }
  
          // Create a PointAnnotation.
          try {
            this.pointAnnotation = await this.mapController.addPointAnnotation(pointAnnotationOptions);
          } catch (e) {
            console.error(`Failed to create the pointAnnotation. Code: ${e.code}; message: ${e.message}`);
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/Jm8pvpVqTfyYrcOrw0JlgQ/en-us_image_0000002828550409.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=115C3EB278F48417186A47B4D80CCC24A492FB79579C9B88C506A7FD3D581F61)
3. Modify the attributes of the PointAnnotation.
  ```
  // Set the zoom level range for display of the PointAnnotation to 3–14.
  this.pointAnnotation.setZoom(3,14);
  // Set the collision priority of the PointAnnotation to 10.
  this.pointAnnotation.setPriority(10);
  ```

#### Setting a Listener for PointAnnotation Tap Events

```
let callback = (pointAnnotation: map.PointAnnotation) => {
  console.info("pointAnnotationClick", `pointAnnotationClick: ${pointAnnotation.getId()}`);
};
this.mapEventManager.on("pointAnnotationClick", callback);
```

#### Setting an Animation for a PointAnnotation

Call the [setAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-basepriorityoverlay#setanimation) method of [PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation) to set an animation.

Call the [startAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-basepriorityoverlay#startanimation) method of [PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation) to start an animation.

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
this.pointAnnotation.setAnimation(animation);
this.pointAnnotation.startAnimation();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/EXW4E2i-SD2PLRQLgGfLGQ/en-us_image_0000002828670341.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=789C1988D6C6BE42A1E5A1EA540E976E2DA13243AF6AE7F7B6680EC350EE0109)

#### Setting an Animation for the PointAnnotation Title

Call the [setTitleAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation#settitleanimation) method of [PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation) to set a title animation.

Call the [startTitleAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation#starttitleanimation) method of [PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation) to start the title animation.

```
let animation: map.FontSizeAnimation = new map.FontSizeAnimation(15, 45);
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
animation.setFillMode(map.AnimationFillMode.FORWARDS);
// Set the animation replay mode.
animation.setRepeatMode(map.AnimationRepeatMode.REVERSE);
// Set an animation interpolator.
animation.setInterpolator(Curve.Linear);
// Set the number of times the animation is replayed.
animation.setRepeatCount(100);
this.pointAnnotation.setTitleAnimation(animation);
this.pointAnnotation.startTitleAnimation();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/ZrmHd_kIRhWpjoP1RvEeww/en-us_image_0000002800270452.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=0003C1FBD585C5370D80BBBD4BF24BD106104BBC5F1E60C21194E7863DC5DE84)
