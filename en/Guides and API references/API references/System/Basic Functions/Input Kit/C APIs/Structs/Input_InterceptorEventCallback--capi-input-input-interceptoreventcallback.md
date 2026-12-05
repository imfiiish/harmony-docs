---
title: "Input_InterceptorEventCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-interceptoreventcallback
fileName: capi-input-input-interceptoreventcallback
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > C APIs > Structs"
updated: "2026-12-02 12:02:17"
---
# Input_InterceptorEventCallback

```
typedef struct Input_InterceptorEventCallback {...} Input_InterceptorEventCallback
```

#### Overview

The Input_InterceptorEventCallback struct defines the callback function types required for input event interception, supporting the interception of mouse events, touchscreen input events, and axis events.

**Since**: 12

**Related module**: [input](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input)

**Header file**: [oh_input_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Input_MouseEventCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#input_mouseeventcallback) mouseCallback | Callback for the mouse event. |
| [Input_TouchEventCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#input_toucheventcallback) touchCallback | Callback used to return the touch event. |
| [Input_AxisEventCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#input_axiseventcallback) axisCallback | Callback for the axis event. |
