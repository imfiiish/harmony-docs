---
title: "Input_TouchEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-touchevent
fileName: capi-input-input-touchevent
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > C APIs > Structs"
updated: "2026-12-02 12:02:33"
---
# Input_TouchEvent

```
typedef struct Input_TouchEvent Input_TouchEvent
```

#### Overview

Defines the touchscreen input event object, which is used to represent detailed information about touchscreen input, including the touch point position, touch state, and timestamp.

**Since**: 12

**Related module**: [input](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input)

**Header file**: [oh_input_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h)

**Related APIs**:

| Name | Description |
| --- | --- |
| [OH_Input_CreateTouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createtouchevent) | Creates a touch event object. You can call [OH_Input_DestroyTouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroytouchevent) to destroy a touch event object. |
| [OH_Input_DestroyTouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroytouchevent) | Destroys a touch event object. |
