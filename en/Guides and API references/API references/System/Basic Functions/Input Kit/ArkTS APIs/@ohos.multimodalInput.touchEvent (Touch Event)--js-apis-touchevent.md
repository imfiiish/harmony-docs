---
title: "@ohos.multimodalInput.touchEvent (Touch Event)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-touchevent
fileName: js-apis-touchevent
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > ArkTS APIs"
updated: "2026-12-02 12:01:56"
---
# @ohos.multimodalInput.touchEvent (Touch Event)

The **touchEvent** module provides touch events reported by a device. It is inherited from [InputEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputevent).

- The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { KeyAction,ToolType,SourceType,Touch,TouchEvent } from '@kit.InputKit';
```

#### Action

Enumerates the touch event types.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Value | Description |
| --- | --- | --- |
| CANCEL | 0 | Touch canceled. The **DOWN** event of the touchscreen is interrupted unexpectedly and does not close normally. For example, the **CANCEL** event is triggered when the finger is pressed but not lifted, the screen is rotated or folded, or a new hover occurs. |
| DOWN | 1 | Touch down. |
| MOVE | 2 | Touch moved. |
| UP | 3 | Touch up. |
| PULL_DOWN | 4 | Drag started. **Since**: 26.0.0 **Model restriction:** This API can be used only in the stage model. |
| PULL_MOVE | 5 | Dragging. **Since**: 26.0.0 **Model restriction:** This API can be used only in the stage model. |
| PULL_UP | 6 | Drag ended. **Since**: 26.0.0 **Model restriction:** This API can be used only in the stage model. |

#### ToolType

Enumerates touch tool types.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Value | Description |
| --- | --- | --- |
| FINGER | 0 | Finger. |
| PEN | 1 | Stylus. |
| RUBBER | 2 | Eraser. |
| BRUSH | 3 | Brush. |
| PENCIL | 4 | Pencil. |
| AIRBRUSH | 5 | Air brush. |
| MOUSE | 6 | Mouse. |
| LENS | 7 | Lens. |

#### SourceType

Enumerates the device types of touch sources. Currently supports reporting of touchscreen, stylus, and touchpad types.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Value | Description |
| --- | --- | --- |
| TOUCH_SCREEN | 0 | Touchscreen. |
| PEN | 1 | Stylus. |
| TOUCH_PAD | 2 | Touchpad. |

#### Touch

Defines the touch point information.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | number | No | No | Touch event ID. |
| pressedTime | number | No | No | Press timestamp, in microseconds (μs) since the system starts. |
| screenX | number | No | No | X coordinate of the touch event in the relative coordinate system with the upper-left corner of the specified screen as the origin. Currently, only integers are supported. The unit is pixels. |
| screenY | number | No | No | Y coordinate of the touch event in the relative coordinate system with the upper-left corner of the specified screen as the origin. Currently, only integers are supported. The unit is pixels. |
| windowX | number | No | No | X coordinate in the relative coordinate system with the upper-left corner of the window where the touch is located as the origin. Currently, only integers are supported. The unit is pixels. |
| windowY | number | No | No | Y coordinate in the relative coordinate system with the upper-left corner of the window where the touch is located as the origin. Currently, only integers are supported. The unit is pixels. |
| pressure | number | No | No | Pressure value. The value range is [0.0, 1.0]. The value **0.0** indicates that the pressure is not supported. |
| width | number | No | No | Width of the touch area, in pixels. The value can only be an integer. |
| height | number | No | No | Height of the touch area, in pixels. The value can only be an integer. |
| tiltX | number | No | No | Angle relative to the YZ plane, in degrees. The value range is [-90, 90]. A positive value indicates a rightward tilt. |
| tiltY | number | No | No | Angle relative to the XZ plane, in degrees. The value range is [-90, 90]. A positive value indicates a downward tilt. |
| toolX | number | No | No | X coordinate of the tool area center in the relative coordinate system with the upper-left corner of the specified screen as the origin. Currently, only integers are supported. The unit is pixels. |
| toolY | number | No | No | Y coordinate of the tool area center in the relative coordinate system with the upper-left corner of the specified screen as the origin. Currently, only integers are supported. The unit is pixels. |
| toolWidth | number | No | No | Width of the tool area, in pixels. The value can only be an integer. |
| toolHeight | number | No | No | Height of the tool area, in pixels. The value can only be an integer. |
| rawX | number | No | No | X coordinate of the input device. Currently, only integers are supported. The unit is pixels. |
| rawY | number | No | No | Y coordinate of the input device. Currently, only integers are supported. The unit is pixels. |
| toolType | [ToolType](#tooltype) | No | No | Tool type. |
| globalX20+ | number | No | Yes | X coordinate of the touch event in the global coordinate system with the upper-left corner of the primary screen as the origin, in px. When being used as an output parameter, its value is reported by the system. |
| globalY20+ | number | No | Yes | Y coordinate of the touch event in the global coordinate system with the upper-left corner of the primary screen as the origin, in px. When being used as an output parameter, its value is reported by the system. |

#### TouchEvent

Defines a touch event.

**System capability**: SystemCapability.MultimodalInput.Input.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| action | [Action](#action) | No | No | Event type. |
| touch | [Touch](#touch) | No | No | Current touch point. |
| touches | [Touch](#touch)[] | No | No | All touch points. |
| sourceType | [SourceType](#sourcetype) | No | No | Device type of the touch source. |
