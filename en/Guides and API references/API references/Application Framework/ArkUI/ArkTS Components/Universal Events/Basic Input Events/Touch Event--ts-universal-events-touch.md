---
title: "Touch Event"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch
fileName: ts-universal-events-touch
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Events > Basic Input Events"
updated: "2026-12-02 11:59:15"
---
# Touch Event

A touch event is triggered when a finger, stylus, or left mouse button is pressed against, swipes on, or is lifted from a component. It can be used to obtain information such as the touch type, touch point position, touch point changes, and historical points. It applies to interaction scenarios such as tapping, swiping, and multi-touch, helping the app respond to user touch behavior.

- The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- For details about event distribution, see [Event Interaction Pipeline](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-basic-principles#event-interaction-pipeline). For details about the gesture event processing process, see [Multi-level Gesture Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-gesture-events-multi-level-gesture).
- To bind a gesture event, see [Gesture Binding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings).

#### onTouch

onTouch(event: (event: TouchEvent) => void): T

Triggered by a finger or stylus touch action. A touch event [bubbles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-basic-principles#event-bubbling) by default and can be consumed by multiple components. To prevent bubbling, use the **stopPropagation** method of [TouchEvent](#touchevent). When the left mouse button is pressed, the corresponding event is also converted into a touch event and triggers this callback.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | (event: [TouchEvent](#touchevent)) => void | Mandatory | Callback invoked when a touch event is triggered, used to receive and process the **TouchEvent** object. The callback parameter **event** indicates the detailed information of the current touch event. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### TouchEvent

Inherits from [BaseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-customize-judge#baseevent8). In non-event injection scenarios, **changedTouches** contains points resampled at the screen refresh rate, while **touches** contains points reported at the device's refresh rate. As such, **changedTouches** data may differ from **touches**.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [TouchType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#touchtype) | No | No | Type of the touch event. **Atomic service API:** This API can be used in atomic services since API version 11. |
| touches | [TouchObject](#touchobject)[] | No | No | Information about all touch points (multi-touch) on the screen. Each element represents a touch point. Check whether this attribute is empty before using it. **Atomic service API:** This API can be used in atomic services since API version 11. |
| changedTouches | [TouchObject](#touchobject)[] | No | No | Information about the touch points that have changed and triggered the event. Check whether this attribute is empty before using it. **Atomic service API:** This API can be used in atomic services since API version 11. |
| stopPropagation | () => void | No | No | Use to block [event bubbling](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-basic-principles#event-bubbling). **Atomic service API:** This API can be used in atomic services since API version 11. |
| preventDefault12+ | () => void | No | No | Use to prevent the default event. This is applicable to scenarios where the default behavior of a component needs to be intercepted and custom processing needs to be performed. **Note:** This API is supported only by some components. Currently supported component: [Hyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-hyperlink). An exception is thrown when this API is used by an unsupported component. Asynchronous calling and the **Modifier** API are not supported. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| eventHandleId24+ | number | No | Yes | Unique identifier used for event processing. Value range: [0, +∞) **Note:** This field is used when distributing events through the [postInputEventWithStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#postinputeventwithstrategy24) API. Each time an event is distributed, this field increases by **100000**. Distributing events multiple times with the same **eventHandleId** will cause abnormal event responses. This field needs to be assigned only when constructing an event; in other cases, you do not need to handle it. **Atomic service API:** This API can be used in atomic services since API version 24. **Model restriction:** This API can be used only in the stage model. |

**Error codes**

For details about the error codes, see [Interaction Event Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-event).

| Error Code | Error Message |
| --- | --- |
| 100017 | Component does not support prevent function. |

#### getHistoricalPoints10+

getHistoricalPoints(): Array<HistoricalPoint>

Obtains all historical points of the current frame. The touch event frequency per frame varies with the device. This API can be called only in [TouchEvent](#touchevent) to obtain information about the historical points of the current frame when [onTouch](#ontouch) is triggered. [onTouch](#ontouch) is usually called only once per frame. If the number of [TouchEvent](#touchevent) objects received in the current frame is greater than 1, the last point of the frame is returned through [onTouch](#ontouch), and the remaining points are treated as historical points. If multiple fingers report events in the same frame, **onTouch** may be triggered multiple times.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| Array<[HistoricalPoint](#historicalpoint10)> | Array of historical points. |

#### TouchObject

#### Attributes

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [TouchType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#touchtype) | No | No | Type of the touch event. **Atomic service API:** This API can be used in atomic services since API version 11. |
| id | number | No | No | Unique identifier of the finger. **Atomic service API:** This API can be used in atomic services since API version 11. |
| x | number | No | No | X coordinate of the touch point in the [component coordinates](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system) relative to the event response component. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. |
| y | number | No | No | Y coordinate of the touch point in the [component coordinates](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system) relative to the event response component. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. |
| windowX10+ | number | No | No | X coordinate of the touch point in the current application window coordinates. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| windowY10+ | number | No | No | Y coordinate of the touch point in the current application window coordinates. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| displayX10+ | number | No | No | X coordinate of the touch point in the current application screen coordinates. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| displayY10+ | number | No | No | Y coordinate of the touch point in the current application screen coordinates. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| screenX(deprecated) | number | No | No | X coordinate of the touch point in the current application window coordinates. Unit: vp **Note:** This API is supported since API version 7 and deprecated since API version 10. You are advised to use windowX instead. |
| screenY(deprecated) | number | No | No | Y coordinate of the touch point in the current application window coordinates. Unit: vp **Note:** This API is supported since API version 7 and deprecated since API version 10. You are advised to use windowY instead. |
| pressedTime15+ | number | No | Yes | Time when the current finger is pressed. Unit: ns **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| pressure15+ | number | No | Yes | Pressure value of the current finger press. Value range: [0, 65535). The greater the pressure, the larger the value. **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| width15+ | number | No | Yes | Width of the press area of the current finger. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| height15+ | number | No | Yes | Height of the press area of the current finger. Unit: vp **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| hand15+ | [InteractionHand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#interactionhand15) | No | Yes | Whether the event is triggered by a left-hand or right-hand tap. **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| globalDisplayX20+ | number | No | Yes | X coordinate of the touch point in the [global coordinates](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-terminology#global-coordinate-system). Unit: vp Value range: (-∞, +∞) **Atomic service API:** This API can be used in atomic services since API version 20. **Model restriction:** This API can be used only in the stage model. |
| globalDisplayY20+ | number | No | Yes | Y coordinate of the touch point in the [global coordinates](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-terminology#global-coordinate-system). Unit: vp Value range: (-∞, +∞) **Atomic service API:** This API can be used in atomic services since API version 20. **Model restriction:** This API can be used only in the stage model. |

#### getCurrentLocalPosition

getCurrentLocalPosition?(): Coordinate2D

Obtains the coordinates of the touch position relative to the upper left corner of the current component's real-time position.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [Coordinate2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#coordinate2d) | Coordinates of the touch position relative to the upper left corner of the current component's real-time position. |

#### HistoricalPoint10+

Provides historical touch point information.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| touchObject | [TouchObject](#touchobject) | No | No | Basic touch event information for the historical point. |
| size | number | No | No | Size of the touch area between the finger and the screen in the touch event corresponding to the historical point. Default value: **0** Value range: [0, +∞) |
| force | number | No | No | Pressure of the touch event corresponding to the historical point. Default value: **0** Value range: [0, 65535). A larger value indicates a higher pressure. |
| timestamp | number | No | No | Timestamp of the touch event corresponding to the historical point, representing the time interval from system boot when the event is triggered. Unit: ns |

#### Examples

#### Example 1: Obtaining Touch Event Parameters

This example shows how to configure a touch event for a button. When the button is touched, it obtains relevant parameters of the event.

```
// xxx.ets
@Entry
@Component
struct TouchExample {
  @State text: string = '';
  @State eventType: string = '';

  build() {
    Column() {
      Button('Touch').height(40).width(100)
        .onTouch((event?: TouchEvent) => {
          if (event && event.sourceTool === SourceTool.Finger) {
            if (event.type === TouchType.Down) {
              this.eventType = 'Down';
            }
            if (event.type === TouchType.Up) {
              this.eventType = 'Up';
            }
            if (event.type === TouchType.Move) {
              this.eventType = 'Move';
            }
            // 1. Press and hold the screen and tap the Home key to return to the home screen. In this case, Cancel is triggered.
            // 2. On a foldable phone, fold the phone to switch to the outer screen while the app is being pressed and held on the screen. In this case, Cancel is triggered.
            if (event.type === TouchType.Cancel) {
              this.eventType = 'Cancel';
            }
            if (event.touches.length > 0) {
              this.text = 'TouchType:' + this.eventType
                + '\nDistance between touch point and touch element:'
                + '\n  x: ' + event.touches[0].x + '\n  y: ' + event.touches[0].y
                + '\n  width: ' + event.touches[0].width + '\n  height: ' + event.touches[0].height
                + '\n  pressedTime: ' + event.touches[0].pressedTime
                + '\n  pressure: ' + event.touches[0].pressure
                + '\nComponent globalPos:'
                + '\n  x: ' + event.target.area.globalPosition.x + '\n  y: ' + event.target.area.globalPosition.y
                + '\n  width: ' + event.target.area.width + '\n  height: ' + event.target.area.height
                + '\ntargetDisplayId: ' + event.targetDisplayId;
            }
          }
        })
      Button('Touch').height(50).width(200).margin(20)
        .onTouch((event?: TouchEvent) => {
          if (event) {
            if (event.type === TouchType.Down) {
              this.eventType = 'Down';
            }
            if (event.type === TouchType.Up) {
              this.eventType = 'Up';
            }
            if (event.type === TouchType.Move) {
              this.eventType = 'Move';
            }
            // 1. Press and hold the screen and tap the Home key to return to the home screen. In this case, Cancel is triggered.
            // 2. On a foldable phone, fold the phone to switch to the outer screen while the app is being pressed and held on the screen. In this case, Cancel is triggered.
            if (event.type === TouchType.Cancel) {
              this.eventType = 'Cancel';
            }
            if (event.touches.length > 0) {
              this.text = 'TouchType:' + this.eventType
                + '\nDistance between touch point and touch element:'
                + '\n  x: ' + event.touches[0].x + '\n  y: ' + event.touches[0].y
                + '\n  width: ' + event.touches[0].width + '\n  height: ' + event.touches[0].height
                + '\n  pressedTime: ' + event.touches[0].pressedTime
                + '\n  pressure: ' + event.touches[0].pressure
                + '\nComponent globalPos:'
                + '\n  x: ' + event.target.area.globalPosition.x + '\n  y: ' + event.target.area.globalPosition.y
                + '\n  width: ' + event.target.area.width + '\n  height: ' + event.target.area.height
                + '\ntargetDisplayId: ' + event.targetDisplayId;
            }
          }
        })
      Text(this.text)
    }.width('100%').padding(30)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/anD_e77HT6qvpr4so1nr_Q/en-us_image_0000002800270854.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=26B0B144E733473690C5103C0BD0DEDAEA5C5F40E229AE58025EEFD7D474212F)

#### Example 2: Obtaining the Real-Time Position of a Component

This example uses the [getCurrentLocalPosition](#getcurrentlocalposition) method to obtain the coordinates of the touch position relative to the upper left corner of the current component's real-time position.

Since API version 26.0.0, the **getCurrentLocalPosition** API is supported.

```
// xxx.ets
@Entry
@Component
struct GetCurrentLocalPositionExample {
  @State positionText: string = '';
  @State textOffsetY: number = 0;

  build() {
    Column() {
      Button('Touch to obtain the coordinates of the touch position relative to the upper left corner of the component's real-time position').translate({ y: this.textOffsetY })
        .onTouch((event?: TouchEvent) => {
          if (event) {
            this.textOffsetY = -200;
            setTimeout(() => {
              let localPos: Coordinate2D | undefined = event.touches.length > 0 ? event.touches[0].getCurrentLocalPosition?.() : undefined;
              this.positionText = `Coordinates relative to the upper left corner of the component's real-time position:\n  x: ${localPos?.x}\n  y: ${localPos?.y}`;
            }, 2000);
          }
        })

      Text(this.positionText)
    }.width('100%')
  }
}
```
