---
title: "OH_NativeXComponent_MouseEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-mouseevent
fileName: capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-mouseevent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_NativeXComponent_MouseEvent

```
typedef struct {...} OH_NativeXComponent_MouseEvent
```

#### Overview

Defines a mouse event. It is used to pass mouse event information in the mouse event callback of **XComponent**, including the coordinates of the touch point relative to the component and the screen, the event timestamp, the mouse action, and the button information.

**Since**: 9

**Related module**: [OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)

**Header file**: [native_interface_xcomponent.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float x | X-coordinate of the mouse point relative to the upper left corner of the current component. Unit: px. |
| float y | Y-coordinate of the mouse point relative to the upper left corner of the current component. Unit: px. |
| float screenX | X-coordinate of the mouse point relative to the upper left corner of the application screen where the **XComponent** is located. Unit: px. |
| float screenY | Y-coordinate of the mouse point relative to the upper left corner of the application screen where the **XComponent** is located. Unit: px. |
| int64_t timestamp | Timestamp of the mouse event. It is the interval between the time when the event is triggered and the time when the system starts, in ns. |
| [OH_NativeXComponent_MouseEventAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_mouseeventaction) action | Action of the current mouse event. For details about the values, see **OH_NativeXComponent_MouseEventAction**, which includes actions such as press, release, and movement. |
| [OH_NativeXComponent_MouseEventButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_mouseeventbutton) button | Button that triggers the current mouse event. For details about the values, see **OH_NativeXComponent_MouseEventButton**, which includes buttons such as the left button, right button, middle button, back button, and forward button. |
