---
title: "TapGesture"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-tapgesture
fileName: ts-basic-gestures-tapgesture
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Gesture Handling > Basic Gestures"
updated: "2026-12-02 11:59:19"
---
# TapGesture

**TapGesture** is used to trigger a tap gesture with one, two, or more taps.

The gesture is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

When both double-tap and single-tap gestures are bound to a component with the double-tap gesture bound first, the single-tap gesture will have a 300 ms delay.

#### APIs

TapGesture(value?: TapGestureParameters)

Creates a tap gesture. Inherits from [GestureInterface<T>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gestureinterfacet11).

When triggered by keyboard or gamepad input, the gesture event's [SourceTool](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#sourcetool9) is **Unknown**, and [SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#sourcetype8) is **KEY** or **JOYSTICK**.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [TapGestureParameters](#tapgestureparameters12) | No | Parameters for the tap gesture. |

#### TapGestureParameters12+

To standardize anonymous object definitions, the element definitions here have been revised in API version 12. While historical version information is preserved for anonymous objects, there may be cases where the outer element's @since version number is higher than inner elements'. This does not affect interface usability.

Defines tap gesture parameters. Inherits from [BaseHandlerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesturehandler#basehandleroptions15).

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| count11+ | number | No | Yes | Number of consecutive taps. If the value is less than 1 or is not set, the default value is used. Default value: **1** Value range: [0, +∞) **NOTE** 1. If multi-tap is configured, the timeout interval between a lift and the next tap is 300 ms. 2. If the distance between the last tapped position and the current tapped position exceeds 60 vp, gesture recognition fails. In multi-finger scenarios, the tapped position is the average position of all fingers involved in the gesture response. **Atomic service API**: This API can be used in atomic services since API version 11. |
| fingers11+ | number | No | Yes | Number of fingers required to trigger a tap. The value ranges from 1 to 10. If the value is less than 1 or is not set, the default value is used. Default value: **1** **NOTE** 1. For a multi-finger gesture, recognition fails if the required number of fingers is not pressed within 300 ms after the first finger; when fingers are lifted, if the remaining number of fingers is below the threshold after lifting, all fingers must be lifted within 300 ms for the gesture to be successfully recognized. 2. When the number of fingers touching the screen exceeds the set value, the gesture can be recognized. **Atomic service API**: This API can be used in atomic services since API version 11. |
| distanceThreshold | number | No | Yes | Movement threshold for the tap gesture. If the value is less than or equal to 0 or is not set, the default value is used. Default value: 2³¹-1 Unit: vp **NOTE** If the finger movement exceeds the preset movement threshold, the tap gesture recognition fails. If the default threshold is used during initialization and the finger moves beyond the component's touch target, the tap gesture recognition fails. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### Events

The component binds gesture objects of different **GestureType** instances through gesture events. Each gesture object provides gesture-related information in the gesture response event. In the following example, the **TapGesture** object provides gesture-related information in the [onAction](#onaction) event. For details about the event definitions of other gestures, see the corresponding gesture sections. To bind multiple gestures, use [combined gestures](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-combined-gestures).

In **fingerList** of [GestureEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gestureevent), the index of a finger corresponds to its position, that is, the ID of a finger in **fingerList[index]** refers to its index. If a finger is pressed first and does not participate in triggering of the current gesture, its position in **fingerList** is left empty. You are advised to use **fingerInfos** when possible.

#### onAction

onAction(event: (event: GestureEvent) => void)

Triggered when the tap gesture is recognized.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | (event: [GestureEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gestureevent)) => void | Yes | Callback for the tap event. |

#### EventLocationInfo20+

Provides coordinate information for tap gestures.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | X coordinate relative to the upper left corner of the component. Value range: [0, +∞) Unit: vp **Atomic service API**: This API can be used in atomic services since API version 20. |
| y | number | No | No | Y coordinate relative to the upper left corner of the component. Value range: [0, +∞) Unit: vp **Atomic service API**: This API can be used in atomic services since API version 20. |
| windowX | number | No | No | X coordinate relative to the upper left corner of the window. Value range: [0, +∞) Unit: vp **Atomic service API**: This API can be used in atomic services since API version 20. |
| windowY | number | No | No | Y coordinate relative to the upper left corner of the window. Value range: [0, +∞) Unit: vp **Atomic service API**: This API can be used in atomic services since API version 20. |
| displayX | number | No | No | X coordinate relative to the upper left corner of the screen. Value range: [0, +∞) Unit: vp **Atomic service API**: This API can be used in atomic services since API version 20. |
| displayY | number | No | No | Y coordinate relative to the upper left corner of the screen. Value range: [0, +∞) Unit: vp **Atomic service API**: This API can be used in atomic services since API version 20. |
| globalDisplayX23+ | number | No | Yes | X coordinate in the coordinate system with the upper left corner of the main screen as the origin. Unit: vp Value range: [0, +∞) **Atomic service API**: This API can be used in atomic services since API version 23. |
| globalDisplayY23+ | number | No | Yes | Y coordinate in the coordinate system with the upper left corner of the main screen as the origin. Unit: vp Value range: [0, +∞) **Atomic service API**: This API can be used in atomic services since API version 23. |

#### Example

#### Example 1: Implementing Double-Tap Gesture Recognition

This example demonstrates the recognition of a double-tap gesture using **TapGesture**.

```
// xxx.ets
@Entry
@Component
struct TapGestureExample {
  @State value: string = '';

  build() {
    Column() {
      // The gesture event is triggered by double-tapping.
      Text('Click twice').fontSize(28)
        .gesture(
        TapGesture({ count: 2 })
          .onAction((event: GestureEvent) => {
            if (event) {
              this.value = JSON.stringify(event.fingerList[0])
            }
          })
        )
      Text(this.value)
    }
    .height(300)
    .width(300)
    .padding(20)
    .border({ width: 3 })
    .margin(30)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/WVVFBNNwSFuDJEc6_lAL5w/en-us_image_0000002828550925.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130526Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C752CD7B4465D79C6C93942D999DAB2E7847EDA50AEB3A0478689A9A195B679)

#### Example 2: Obtaining Coordinates of a Single-Tap Gesture

This example demonstrates how to obtain the coordinates of a single-tap gesture using **TapGesture**.

```
// xxx.ets
@Entry
@Component
struct TapGestureExample {

  build() {
    Column() {
      Text('Click Once').fontSize(28)
        .gesture(
          TapGesture({ count: 1, fingers: 1 })
            .onAction((event: GestureEvent | undefined) => {
              if (event) {
                console.info(`x = ${JSON.stringify(event.tapLocation?.x)}`)
                console.info(`y = ${JSON.stringify(event.tapLocation?.y)}`)
                console.info(`windowX = ${JSON.stringify(event.tapLocation?.windowX)}`)
                console.info(`windowY = ${JSON.stringify(event.tapLocation?.windowY)}`)
                console.info(`displayX = ${JSON.stringify(event.tapLocation?.displayX)}`)
                console.info(`displayY = ${JSON.stringify(event.tapLocation?.displayY)}`)
                // The globalDisplayX and globalDisplayY attributes are added since API version 23.
                console.info(`globalDisplayX = ${JSON.stringify(event.tapLocation?.globalDisplayX)}`)
                console.info(`globalDisplayY = ${JSON.stringify(event.tapLocation?.globalDisplayY)}`)
              }
            })
        )
    }
    .height(200)
    .width(300)
    .padding(20)
    .border({ width: 3 })
    .margin(30)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/k20NSETLRtCQ9VhswN3C_w/en-us_image_0000002828670857.png?HW-CC-KV=V1&HW-CC-Date=20261205T130526Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E604A57034B151AC54A95F1967A011A538A8A03887D7EAA40A18CC428DD0FB9)
