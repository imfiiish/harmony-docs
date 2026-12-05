---
title: "Input_AxisEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-axisevent
fileName: capi-input-input-axisevent
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > C APIs > Structs"
updated: "2026-12-02 12:02:37"
---
# Input_AxisEvent

```
typedef struct Input_AxisEvent Input_AxisEvent
```

#### Overview

Defines an axis event object, which is used to represent axis event data from an input device, such as joystick movement on a gamepad and mouse wheel scrolling. You can obtain axis value changes from the input device through axis events to implement precise input control and enhance user interaction experience.

**Since**: 12

**Related module**: [input](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input)

**Header file**: [oh_input_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h)

**Related APIs**:

| Name | Description |
| --- | --- |
| [OH_Input_CreateAxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createaxisevent) | Creates an axis event object. You can call [OH_Input_DestroyAxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroyaxisevent) to destroy an axis event object. |
| [OH_Input_DestroyAxisEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroyaxisevent) | Destroys an axis event object. |
