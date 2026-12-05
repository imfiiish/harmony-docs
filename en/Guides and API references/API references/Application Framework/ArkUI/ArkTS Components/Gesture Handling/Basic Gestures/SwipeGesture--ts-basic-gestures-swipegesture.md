---
title: "SwipeGesture"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-swipegesture
fileName: ts-basic-gestures-swipegesture
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Gesture Handling > Basic Gestures"
updated: "2026-12-02 11:59:59"
---
# SwipeGesture

**SwipeGesture** is used to trigger a swipe gesture. This gesture is successfully recognized when the swipe speed exceeds the specified threshold, which is 100 vp/s by default.

This gesture is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.

#### APIs

#### SwipeGesture

SwipeGesture(value?: { fingers?: number; direction?: SwipeDirection; speed?: number })

Sets the parameters for the swipe gesture. Inherits from [GestureInterface<T>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gestureinterfacet11).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | { fingers?: number; direction?: SwipeDirection; speed?: number } | No | Parameters for the swipe gesture. - **fingers**: minimum number of fingers to trigger the swipe gesture. Default value: **1** Value range: [1, 10]. - **direction**: direction in which the swipe gesture can be recognized. Default value: **SwipeDirection.All** - **speed**: minimum speed of the swipe gesture. Default value: 100 vp/s Value range: (0, +∞). **NOTE** If the value is less than or equal to 0, it will be converted to the default value. |

#### SwipeGesture15+

SwipeGesture(options?: SwipeGestureHandlerOptions)

Sets the parameters for the swipe gesture. Compared with [SwipeGesture](#swipegesture-1), this API adds the **isFingerCountLimited** parameter to **options**, which determines whether to enforce the exact number of fingers touching the screen.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [SwipeGestureHandlerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesturehandler#swipegesturehandleroptions) | No | Parameters of the swipe gesture handler. |

#### SwipeDirection

Enumerates the directions in which the swipe gesture can be recognized.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| All | - | All directions. |
| Horizontal | - | Horizontal direction. The gesture is triggered when the angle between the finger moving direction and the x-axis is less than 45 degrees. |
| Vertical | - | Vertical direction. The gesture is triggered when the angle between the finger moving direction and the y-axis is less than 45 degrees. |
| None | - | Swiping disabled. |

#### Events

In **fingerList** of [GestureEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gestureevent), the index of a finger corresponds to its position, that is, the ID of a finger in **fingerList[index]** refers to its index. If a finger is pressed first and does not participate in triggering of the current gesture, its position in **fingerList** is left empty. You are advised to use **fingerInfos**.

#### onAction

onAction(event: (event: GestureEvent) => void)

Triggered when the swipe gesture is recognized.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | (event: [GestureEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gestureevent)) => void | Yes | Callback for the gesture event. |

#### Example

This example demonstrates how to implement swipe gesture recognition.

```
// xxx.ets
@Entry
@Component
struct SwipeGestureExample {
  @State rotateAngle: number = 0;
  @State speed: number = 1;

  build() {
    Column() {
      Column() {
        Text("SwipeGesture speed\n" + this.speed)
        Text("SwipeGesture angle\n" + this.rotateAngle)
      }
      .border({ width: 3 })
      .width(300)
      .height(200)
      .margin(100)
      .rotate({ angle: this.rotateAngle })
      // This event is triggered when the user swipes vertically with one finger.
      .gesture(
      SwipeGesture({ direction: SwipeDirection.Vertical })
        .onAction((event: GestureEvent) => {
          if (event) {
            this.speed = event.speed
            this.rotateAngle = event.angle
          }
        })
      )
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/sNNdHO8fTnKBRCTVZd-6fg/en-us_image_0000002828550929.png?HW-CC-KV=V1&HW-CC-Date=20261205T130526Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DC4ECF6FB341E1915B16F3FF9456FF10F36218FB20B36AF138571007C04A570)
