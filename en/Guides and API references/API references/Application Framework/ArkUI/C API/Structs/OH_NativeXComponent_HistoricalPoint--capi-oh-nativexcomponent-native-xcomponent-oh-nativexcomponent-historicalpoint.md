---
title: "OH_NativeXComponent_HistoricalPoint"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-historicalpoint
fileName: capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-historicalpoint
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_NativeXComponent_HistoricalPoint

```
typedef struct {...} OH_NativeXComponent_HistoricalPoint
```

#### Overview

Represents a historical touch point.

**Since**: 10

**Related module**: [OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)

**Header file**: [native_interface_xcomponent.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t id | Unique identifier of the finger. |
| float screenX | X-coordinate of the touch point relative to the upper left corner of the application window where the XComponent is located. |
| float screenY | Y-coordinate of the touch point relative to the upper left corner of the application window where the XComponent is located. |
| float x | X-coordinate of the touch point relative to the left edge of the XComponent. |
| float y | Y-coordinate of the touch point relative to the upper edge of the XComponent. |
| [OH_NativeXComponent_TouchEventType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_toucheventtype) type | Touch type of the touch event. |
| double size | Contact area between the finger pad and the screen. |
| float force | Pressure of the touch event. |
| int64_t timeStamp | Timestamp of the touch event. It is interval between the time when the event is triggered and the time when the system starts, in nanoseconds. |
| float titlX | Angle between the projection on the x-y plane and the z-axis of the touch event. |
| float titlY | Angle between the projection on the y-z plane and the z-axis of the current touch event. |
| [OH_NativeXComponent_TouchEvent_SourceTool](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_touchevent_sourcetool) sourceTool | Source tool of the touch event. |
