---
title: "Input_KeyState"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-keystate
fileName: capi-input-input-keystate
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > C APIs > Structs"
updated: "2026-12-02 12:02:27"
---
# Input_KeyState

```
typedef struct Input_KeyState Input_KeyState
```

#### **Overview**

Defines key information used to identify key behavior. For example, the "Ctrl" key information includes the key value and key state. It is applicable to scenarios such as hotkey processing, input event state management, and key state detection.

**Since**: 12

**Related module**: [input](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input)

**Header file**: [oh_input_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h)

**Related APIs**:

| Name | Description |
| --- | --- |
| [OH_Input_CreateKeyState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createkeystate) | Creates a key state struct object. Destroys the key state struct object by calling [OH_Input_DestroyKeyState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroykeystate). |
| [OH_Input_DestroyKeyState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroykeystate) | Destroys the key state struct object. |
