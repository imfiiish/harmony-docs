---
title: "Interface (BasePriorityOverlay)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-basepriorityoverlay
fileName: map-map-basepriorityoverlay
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs > map (Map Display)"
updated: "2026-12-02 11:55:16"
---
# Interface (BasePriorityOverlay)

#### Modules to Import

```
import { map, mapCommon } from '@kit.MapKit';
```

#### BasePriorityOverlay

Base class of overlays with priority control, which inherits from [BaseOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-baseoverlay). [PointAnnotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-pointannotation) and [Bubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-bubble) inherit from base class.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

#### getMaxZoom

getMaxZoom(): number

Obtains the maximum zoom level of an overlay.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| number | Maximum zoom level of an overlay. |

**Example:**

```
// Use a PointAnnotation as an example.
let pointAnnotationOptions: mapCommon.PointAnnotationParams = {
  position: {
    latitude: 32.120750,
    longitude: 118.788765
  },
  titles: [{
    content: "Nanjing Confucius Temple"
  }],
  // The icon must be stored in the resources/rawfile directory.
  icon: 'icon.png'
};
let pointAnnotation: map.PointAnnotation = await this.mapController.addPointAnnotation(pointAnnotationOptions);
let maxZoom: number = pointAnnotation.getMaxZoom();
```

#### getMinZoom

getMinZoom(): number

Obtains the minimum zoom level of an overlay.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| number | Minimum zoom level of an overlay. |

**Example:**

```
// Use a PointAnnotation as an example.
let minZoom: number = pointAnnotation.getMinZoom();
```

#### setPriority

setPriority(priority: number): void

Sets the collision priority of an overlay. A larger value indicates a lower priority.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| priority | number | Yes | Collision priority of an overlay. A larger value indicates a lower priority. |

**Example:**

```
// Use a PointAnnotation as an example.
pointAnnotation.setPriority(100);
```

#### setZoom

setZoom(minZoom: number, maxZoom: number): void

Sets the zoom levels of an overlay.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| minZoom | number | Yes | Minimum zoom level of an overlay. The value ranges from 2 to 20. If the passed value is greater than 20, the minimum zoom level will be 20. If the passed value is less than 2, the minimum zoom level will be 2. **Note:** If the value of **minZoom** is greater than that of **maxZoom**, this method will not work. |
| maxZoom | number | Yes | Maximum zoom level of an overlay. The value ranges from 2 to 20. If the passed value is greater than 20, the maximum zoom level will be 20. If the passed value is less than 2, the maximum zoom level will be 2. |

**Example:**

```
// Use a PointAnnotation as an example.
pointAnnotation.setZoom(3, 10);
```

#### setAnimation

setAnimation(animation: Animation): void

Sets the animation of an overlay. Only [AlphaAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-alphaanimation), [ScaleAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-scaleanimation), and [AnimationSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-animationset) are supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| animation | [Animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-animation) | Yes | Animation. |

**Example:**

```
// Create an alpha animation from 0.2 to 1.
let animation: map.AlphaAnimation = new map.AlphaAnimation(0.2, 1);
// Set the animation duration to 3000 milliseconds.
animation.setDuration(3000);
// Define the callback function triggered when the animation starts.
let callbackStart = () => {
  console.info("animationStart", `callback`);
};
// Define the callback function triggered when the animation ends.
let callbackEnd = () => {
  console.info("animationEnd", `callback`);
};
// Register a listener for animation start events.
animation.on("animationStart", callbackStart);
// Register a listener for animation end events.
animation.on("animationEnd", callbackEnd);
// Set the animation fill mode to BACKWARDS, indicating that the animation returns to the initial state after it ends.
animation.setFillMode(map.AnimationFillMode.BACKWARDS);
// Set the animation replay mode to RESTART, indicating that the animation restarts from the beginning each time it replays.
animation.setRepeatMode(map.AnimationRepeatMode.RESTART);
// Set the number of animation replay times to 100.
animation.setRepeatCount(100);
// Apply the animation to the PointAnnotation.
pointAnnotation.setAnimation(animation);
```

#### startAnimation

startAnimation(): void

Starts the animation of an overlay.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Example:**

```
// Create an alpha animation from 0.2 to 1.
let animation: map.AlphaAnimation = new map.AlphaAnimation(0.2, 1);
// Set the animation duration to 3000 milliseconds.
animation.setDuration(3000);
// Define the callback function triggered when the animation starts.
let callbackStart = () => {
  console.info("animationStart", `callback`);
};
// Define the callback function triggered when the animation ends.
let callbackEnd = () => {
  console.info("animationEnd", `callback`);
};
// Register a listener for animation start events.
animation.on("animationStart", callbackStart);
// Register a listener for animation end events.
animation.on("animationEnd", callbackEnd);
// Set the animation fill mode to BACKWARDS, indicating that the animation returns to the initial state after it ends.
animation.setFillMode(map.AnimationFillMode.BACKWARDS);
// Set the animation replay mode to RESTART, indicating that the animation restarts from the beginning each time it replays.
animation.setRepeatMode(map.AnimationRepeatMode.RESTART);
// Set the number of animation replay times to 100.
animation.setRepeatCount(100);
// Apply the animation to the PointAnnotation.
pointAnnotation.setAnimation(animation);
// Start the animation.
pointAnnotation.startAnimation();
```

#### clearAnimation

clearAnimation(): void

Clears animations of an overlay.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Example:**

```
pointAnnotation.clearAnimation();
```
