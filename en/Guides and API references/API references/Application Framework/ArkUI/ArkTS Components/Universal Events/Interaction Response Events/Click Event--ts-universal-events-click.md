---
title: "Click Event"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click
fileName: ts-universal-events-click
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Events > Interaction Response Events"
updated: "2026-12-02 11:59:15"
---
# Click Event

A click event is used to listen for the interaction behavior triggered when a component is clicked. Through this event, you can obtain click event information such as the click position and trigger source, and can set the click gesture movement threshold in supported APIs. It is suitable for scenarios such as handling component click responses, distinguishing trigger sources, and controlling the click recognition range.

- The event is supported since API version 7. New APIs added in later versions are marked with a superscript to indicate their earliest API version.
- Click events follow the [touch event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch) distribution process. Touch events support custom behaviors such as blocking and pass-through.
- For event distribution, see [Event Interaction Pipeline](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-basic-principles#event-interaction-pipeline). For the gesture event processing process, see [Multi-level Gesture Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-gesture-events-multi-level-gesture).
- When the click event is triggered by a keyboard or gamepad, the callbacks of [onGestureJudgeBegin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-customize-judge#ongesturejudgebegin), [onGestureRecognizerJudgeBegin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-blocking-enhancement#ongesturerecognizerjudgebegin), and [willClick](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onwillclick12) will not be triggered.

#### onClick12+

onClick(event: Callback<ClickEvent>, distanceThreshold: number): T

Called when a click event occurs.

When the device type that triggers the click event is a keyboard or gamepad, the [SourceTool](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#sourcetool9) value of the event is **Unknown**; the [SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#sourcetype8) value of the event is **KEY** when triggered by a keyboard, and **JOYSTICK** when triggered by a gamepad.

The **distanceThreshold** parameter is added to set the movement threshold for click gestures. If the finger movement exceeds the threshold, click gesture recognition fails.

For scenarios where there is no restriction on the finger movement distance during a click, the original API is preferred. To limit finger movement range during a click, use this new API.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

- Since API version 12, the following constraints apply when this API is used in service widgets:
  1. Click events will not be triggered if the finger is pressed for more than 800 ms.
  2. Click events will not be triggered if the finger moves more than 20 px after pressing down.
- This API cannot be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | Callback<[ClickEvent](#clickevent)> | Yes | Callback for the click event, used to receive the **ClickEvent** object when a tap action is triggered. You can obtain the click position, trigger source, and other click event information from this object. |
| distanceThreshold | number | Yes | Movement threshold of the click event. If the value is less than or equal to 0, the default value is used. Default value: **2^31-1** Unit: vp **NOTE** If the finger movement distance exceeds the preset movement threshold, tap recognition fails. If the default threshold is used and the finger moves beyond the component hot zone, tap recognition fails. |

If a swipe is performed but the movement distance does not exceed the click event movement threshold, and the finger is within the component hot zone when lifted, the click event is still triggered.

**Return value**

| Type | Description |
| --- | --- |
| T | Current component, used for chained calls. |

#### onClick

onClick(event: (event: ClickEvent) => void): T

A click action triggers this callback. For click scenarios without a finger movement distance limit, it is recommended to use this API. If you need to limit the finger movement range during a click, it is recommended to use the [onClick](#onclick12) API.

When the device type that triggers the click event is a keyboard or gamepad, the **SourceTool** value of the event is **Unknown**; the [SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#sourcetype8) value of the event is **KEY** when triggered by a keyboard, and **JOYSTICK** when triggered by a gamepad.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

Since API version 9, the following constraints apply when this API is used in service widgets:

1. Click events will not be triggered if the finger is pressed for more than 800 ms.
2. Click events will not be triggered if the finger moves more than 20 px after pressing down.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | (event: [ClickEvent](#clickevent)) => void | Yes | Callback invoked when a click event is triggered, used to receive the **ClickEvent** object. The click position, trigger source, and other click event information can be obtained through this object. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component, used for chained calls. |

#### ClickEvent

Inherits from [BaseEvent](#baseevent8).

#### Attributes

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | X coordinate of the click position in the [component coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system) with the clicked element as the reference. After the [distanceThreshold](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick12) of onClick is set, the click position is the lift-up point. When the event is triggered by a keyboard or gamepad, the click position is the center point of the clicked element. Unit: vp **Widget capability:** This API can be used in ArkTS widgets since API version 9. **Atomic service API:** This API can be used in atomic services since API version 11. |
| y | number | No | No | Y coordinate of the click position in the [component coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system) with the clicked element as the reference. After the **distanceThreshold** of **onClick** is set, the click position is the lift-up point. When the event is triggered by a keyboard or gamepad, the click position is the center point of the clicked element. Unit: vp **Widget capability:** This API can be used in ArkTS widgets since API version 9. **Atomic service API:** This API can be used in atomic services since API version 11. |
| windowX10+ | number | No | No | X coordinate of the click position in the current app window coordinate system. After the **distanceThreshold** of **onClick** is set, the click position is the lift-up point. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| windowY10+ | number | No | No | Y coordinate of the click position in the current app window coordinate system. After the **distanceThreshold** of **onClick** is set, the click position is the lift-up point. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| displayX10+ | number | No | No | X coordinate of the click position in the current app screen coordinate system. After the **distanceThreshold** of **onClick** is set, the click position is the lift-up point. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| displayY10+ | number | No | No | Y coordinate of the click position in the current app screen coordinate system. After the **distanceThreshold** of **onClick** is set, the click position is the lift-up point. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| screenX(deprecated) | number | No | No | X coordinate of the click position in the current app window coordinate system. Unit: vp **Note:** This API is supported since API version 7 and deprecated since API version 10. You are advised to use windowX instead. |
| screenY(deprecated) | number | No | No | Y coordinate of the click position in the current app window coordinate system. Unit: vp **Note:** This API is supported since API version 7 and deprecated since API version 10. You are advised to use windowY instead. |
| preventDefault12+ | () => void | No | No | Used to prevent the default behavior. **Note:** This API is supported only by some components. Currently supported components: **RichEditor** and **Hyperlink**. An exception is thrown when this API is used on unsupported components. Asynchronous calls and the Modifier API are not supported yet. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| hand15+ | [InteractionHand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#interactionhand15) | No | Yes | Whether the event is triggered by a left-hand or right-hand tap. **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| globalDisplayX20+ | number | No | Yes | X coordinate of the click position in the [global coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-terminology#global-coordinate-system). After the **distanceThreshold** of **onClick** is set, the click position is the lift-up point. Unit: vp Value range: (-∞, +∞) **Atomic service API:** This API can be used in atomic services since API version 20. **Model restriction:** This API can be used only in the stage model. |
| globalDisplayY20+ | number | No | Yes | Y coordinate of the click position in the [global coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-terminology#global-coordinate-system). After the **distanceThreshold** of **onClick** is set, the click position is the lift-up point. Unit: vp Value range: (-∞, +∞) **Atomic service API:** This API can be used in atomic services since API version 20. **Model restriction:** This API can be used only in the stage model. |

**Error codes**

For details about the error codes, see [Interaction Event Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-event).

| ID | Error Message |
| --- | --- |
| 100017 | Component does not support prevent function. |

#### getCurrentLocalPosition

getCurrentLocalPosition?(): Coordinate2D

Obtains the coordinates of the click position relative to the upper-left corner of the current component's real-time position. It is suitable for scenarios where the coordinates of the click point relative to the component's current position need to be obtained after the component has been displaced, animated, or its layout has changed.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [Coordinate2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#coordinate2d) | Coordinates of the click position relative to the upper-left corner of the current component's real-time position. |

#### BaseEvent8+

Defines the basic event type.

#### Attributes

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| target | [EventTarget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#eventtarget8) | No | No | Element object that triggers the gesture event. **Widget capability:** This API can be used in ArkTS widgets since API version 9. **Atomic service API:** This API can be used in atomic services since API version 11. |
| timestamp | number | No | No | Event timestamp, which is the time interval from system startup to when the event is triggered. Unit: ns Value range: [0, +∞) **Widget capability:** This API can be used in ArkTS widgets since API version 9. **Atomic service API:** This API can be used in atomic services since API version 11. |
| source | [SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#sourcetype8) | No | No | Type of the event input device. **Widget capability:** This API can be used in ArkTS widgets since API version 9. **Atomic service API:** This API can be used in atomic services since API version 11. |
| pressure9+ | number | No | No | Pressure applied. Default value: 0 Value range: [0,1], with a typical value of 0.913168. The pressure magnitude is positively correlated with the value. On some devices, a value greater than 1 may be returned due to different hardware parameter configurations. **Widget capability:** This API can be used in ArkTS widgets since API version 9. **Atomic service API:** This API can be used in atomic services since API version 11. |
| tiltX9+ | number | No | No | Angle between the projection of the stylus on the device plane and the X-axis of the device plane. Unit: deg Default value: **0** **Widget capability:** This API can be used in ArkTS widgets since API version 9. **Atomic service API:** This API can be used in atomic services since API version 11. |
| tiltY9+ | number | No | No | Angle between the projection of the stylus on the device plane and the Y-axis of the device plane. Unit: deg Default value: 0 **Widget capability:** This API can be used in ArkTS widgets since API version 9. **Atomic service API:** This API can be used in atomic services since API version 11. |
| rollAngle17+ | number | No | Yes | Angle by which the stylus rotates around its long axis, similar to the rotation angle of a screwdriver in use. Value range: [-179, 179], where [0, 179] corresponds to positive angle values [0, 179], and the part [-179, -1] has actual values [65357, 65535]. 0 is the hardware reference baseline and does not mean that the stylus body has no rotation. A positive value indicates clockwise rotation from the baseline direction (the rotation direction determined by the right-hand rule from the stylus body toward the tip is clockwise), and a negative value indicates counterclockwise rotation from the baseline direction. When continuous rotation exceeds ±179, the value jumps to the opposite boundary and continues to change. Unit: deg **Widget capability:** This API can be used in ArkTS widgets since API version 17. **Atomic service API:** This API can be used in atomic services since API version 17. **Model restriction:** This API can be used only in the stage model. |
| sourceTool9+ | [SourceTool](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#sourcetool9) | No | No | Type of the event input source. **Widget capability:** This API can be used in ArkTS widgets since API version 9. **Atomic service API:** This API can be used in atomic services since API version 11. |
| axisHorizontal12+ | number | No | Yes | Horizontal axis value. Default value: **0** **NOTE** Currently, it can be obtained only in a Pan gesture triggered by the mouse wheel or two-finger sliding on the touchpad, or in a Pinch gesture triggered by Ctrl + mouse wheel. For the horizontal scrolling scenario triggered by Shift + mouse wheel, **axisHorizontal** is 0, and the scrolling value is reflected in **axisVertical**. **Widget capability:** This API can be used in ArkTS widgets since API version 12. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| axisVertical12+ | number | No | Yes | Vertical axis value. Default value: **0** **NOTE** Currently, it can be obtained only in a Pan gesture triggered by the mouse wheel or two-finger sliding on the touchpad, or in a Pinch gesture triggered by Ctrl + mouse wheel. For the horizontal scrolling scenario triggered by Shift + mouse wheel, the scrolling value is reflected in **axisVertical**. **Widget capability:** This API can be used in ArkTS widgets since API version 12. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| axisPinch21+ | number | No | Yes | Two-finger pinch scale. Default value: **0** **NOTE** This value can be obtained only in a Pinch gesture triggered by a two-finger pinch operation on the touchpad, or in an axis event. In other scenarios, the default value is obtained. The pinch scale is the ratio of the current distance between the two fingers to the distance when they were initially pressed during the two-finger pinch event. Value range: [0, +∞) **Widget capability:** This API can be used in ArkTS widgets since API version 21. **Atomic service API:** This API can be used in atomic services since API version 21. **Model restriction:** This API can be used only in the stage model. |
| deviceId12+ | number | No | Yes | ID of the input device that triggers the current event. Default value: **0** Value range: [0, +∞) **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| targetDisplayId15+ | number | No | Yes | ID of the screen where the event occurs. Default value: **0** Value range: [0, +∞) **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |

#### EventTarget8+

Type of the **target** parameter in [BaseEvent](#baseevent8).

Represents the display area of the element object that triggers the event.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| area | [Area](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#area8) | No | No | Area information of the target element. **Widget capability:** This API can be used in ArkTS widgets since API version 9. **Atomic service API:** This API can be used in atomic services since API version 11. |
| id15+ | string | No | Yes | [ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#id) set by the developer. Default value: undefined **Widget capability:** This API can be used in ArkTS widgets since API version 15. **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |

#### Example

#### Example 1: Obtaining Click Event Parameters

This example configures a click event [ClickEvent](#clickevent) for a button. When the button is clicked, the relevant parameters of the click event can be obtained.

```
// xxx.ets
@Entry
@Component
struct ClickExample {
  @State text: string = '';

  build() {
    Column() {
      Row({ space: 20 }) {
        Button('Click1').width(100).height(40).id('click1')
          .onClick((event?: ClickEvent) => {
            if (event) {
              this.text =
                `Click Point:\n  windowX:${event.windowX}\n  windowY:${event.windowY}\n  x:${event.x}\n  y:${event.y}\n target:\n  component globalPos:(${event.target.area.globalPosition.x},${event.target.area.globalPosition.y})\n  width:${event.target.area.width}\n  height:${event.target.area.height}\n  id:${event.target.id}\ntargetDisplayId:${event.targetDisplayId}\ntimestamp:${event.timestamp}`;
            }
          }, 20)
        Button('Click2').width(200).height(50).id('click2')
          .onClick((event?: ClickEvent) => {
            if (event) {
              this.text =
                `Click Point:\n  windowX:${event.windowX}\n  windowY:${event.windowY}\n  x:${event.x}\n  y:${event.y}\n target:\n  component globalPos:(${event.target.area.globalPosition.x},${event.target.area.globalPosition.y})\n  width:${event.target.area.width}\n  height:${event.target.area.height}\n  id:${event.target.id}\ntargetDisplayId:${event.targetDisplayId}\ntimestamp:${event.timestamp}`;
            }
          }, 20)
      }.margin(20)

      Text(this.text).margin(15)
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/YxGlLU7dRPufFvlBeXFBiQ/en-us_image_0000002828670741.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE15166C2E9EDD8448385664BEF2A3F36A398B697C86671CB89F1B792FA9CD56)

#### Example 2: Obtaining the Real-Time Position of a Component

This example uses the [getCurrentLocalPosition](#getcurrentlocalposition) method to obtain the coordinates of the upper-left corner of the current component based on its real-time position.

The **getCurrentLocalPosition** API is supported since API version 26.0.0.

```
// xxx.ets
@Entry
@Component
struct GetCurrentLocalPositionExample {
  @State positionText: string = '';
  @State textOffsetY: number = 0;

  build() {
    Column() {
      Button('Tap to obtain the coordinates of the click position relative to the top-left corner of the component's real-time position').translate({ y: this.textOffsetY })
        .onClick((event?: ClickEvent) => {
          if (event) {
            this.textOffsetY = -200;
            // After the component position changes, obtain the coordinates of the click position relative to the top-left corner of the component's real-time position after a delay.
            setTimeout(() => {
              let localPos: Coordinate2D | undefined = event.getCurrentLocalPosition?.();
              this.positionText = `Coordinates relative to the top-left corner of the component's real-time position:\n  x: ${localPos?.x}\n  y: ${localPos?.y}`;
            }, 2000);
          }
        })

      Text(this.positionText)
    }.width('100%')
  }
}
```
