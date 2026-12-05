---
title: "OH_NativeXComponent_TouchEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-touchevent
fileName: capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-touchevent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_NativeXComponent_TouchEvent

```
typedef struct {...} OH_NativeXComponent_TouchEvent
```

#### Overview

Defines the touch event.

**Since**: 8

**Related module**: [OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)

**Header file**: [native_interface_xcomponent.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t id | Unique identifier of the finger. |
| float screenX | X coordinate of the touch point relative to the upper left corner of the application window where the XComponent is located. |
| float screenY | Y coordinate of the touch point relative to the upper left corner of the application window where the XComponent is located. |
| float x | X coordinate of the touch point relative to the left edge of the XComponent. |
| float y | Y coordinate of the touch point relative to the upper edge of the XComponent. |
| [OH_NativeXComponent_TouchEventType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_toucheventtype) type | Touch type of the touch event. |
| double size | Contact area between the finger pad and the screen. |
| float force | Pressure of the touch event. |
| int64_t deviceId | ID of the device where the current touch event is triggered. |
| int64_t timeStamp | Timestamp of the touch point. It is interval between the time when the event is triggered and the time when the system starts, in nanoseconds. |
| [OH_NativeXComponent_TouchPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-touchpoint) touchPoints[OH_NATIVE_XCOMPONENT_MAX_TOUCH_POINTS_NUMBER] | Array of the touch points. For details about **OH_NATIVE_XCOMPONENT_MAX_TOUCH_POINTS_NUMBER**, see [Macros](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#macros) |
| uint32_t numPoints | Number of current touch points. The value **1** indicates single-finger touch, while a value greater than **1** indicates multi-finger touch. |
