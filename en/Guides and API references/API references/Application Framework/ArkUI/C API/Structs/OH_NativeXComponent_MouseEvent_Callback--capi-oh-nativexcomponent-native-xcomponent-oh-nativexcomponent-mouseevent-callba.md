---
title: "OH_NativeXComponent_MouseEvent_Callback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-mouseevent-callback
fileName: capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-mouseevent-callback
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_NativeXComponent_MouseEvent_Callback

```
typedef struct OH_NativeXComponent_MouseEvent_Callback {...} OH_NativeXComponent_MouseEvent_Callback
```

#### Overview

Defines the capability of registering callbacks for mouse events and hover events. You can use this callback struct to listen for mouse and stylus interaction behaviors on **NativeXComponent**, which is applicable to scenarios where pointer input interactions need to be handled on the native side. Among them, **DispatchMouseEvent** focuses on operation behaviors within the component, such as mouse button press, release, and movement, while **DispatchHoverEvent** focuses on hover state changes when the mouse or stylus enters or leaves the component. The two listen to different dimensions and can be registered simultaneously as needed.

**Since**: 9

**Related module**: [OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)

**Header file**: [native_interface_xcomponent.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h)

#### Summary

#### Member Functions

| Name | Description |
| --- | --- |
| [void (*DispatchMouseEvent)(OH_NativeXComponent* component, void* window)](#dispatchmouseevent) | Invoked when a mouse event is triggered. |
| [void (*DispatchHoverEvent)(OH_NativeXComponent* component, bool isHover)](#dispatchhoverevent) | Invoked when a hover event is triggered. |

#### Member Function Description

#### DispatchMouseEvent()

```
void (*DispatchMouseEvent)(OH_NativeXComponent* component, void* window)
```

**Description**

Called when a mouse event (for example, pressing, releasing, or moving a mouse button) is triggered.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| void* window | **NativeWindow** handle associated when the mouse event is triggered. |

#### DispatchHoverEvent()

```
void (*DispatchHoverEvent)(OH_NativeXComponent* component, bool isHover)
```

**Description**

Called when a hover event is triggered. This API is triggered when the mouse or stylus enters or leaves the component.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| bool isHover | Whether the mouse or stylus hovers over the component. The value is **true** when the mouse or stylus enters the component, and **false** when it leaves. |
