---
title: "Input_InterceptorOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-interceptoroptions
fileName: capi-input-input-interceptoroptions
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Input_InterceptorOptions

```
typedef struct Input_InterceptorOptions Input_InterceptorOptions
```

#### **Overview**

Event interceptor options, which are used to configure parameters and rules for input event interception. Interception control for key events, mouse events, touchscreen events, and axis events are supported.

**Since**: 12

**Related module**: [input](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input)

**Header file**: [oh_input_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h)

**Related APIs**:

| Name | Description |
| --- | --- |
| [OH_Input_AddKeyEventInterceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_addkeyeventinterceptor) | Adds an interceptor for key events. If multiple interceptors are added, only the first one takes effect. Key events are intercepted only when the application gains focus. |
| [OH_Input_RemoveKeyEventInterceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_removekeyeventinterceptor) | Removes the interceptor for key events. |
| [OH_Input_AddInputEventInterceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_addinputeventinterceptor) | Adds an interceptor for input events, including mouse, touch, and axis events. If multiple interceptors are added, only the first one takes effect. Key events are intercepted only when the application window is hit. |
| [OH_Input_RemoveInputEventInterceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_removeinputeventinterceptor) | Removes the interceptor for input events, including mouse, touch, and axis events. |
