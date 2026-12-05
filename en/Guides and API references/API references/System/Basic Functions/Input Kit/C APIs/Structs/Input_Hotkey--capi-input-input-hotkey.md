---
title: "Input_Hotkey"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-hotkey
fileName: capi-input-input-hotkey
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > C APIs > Structs"
updated: "2026-12-02 12:02:40"
---
# Input_Hotkey

```
typedef struct Input_Hotkey Input_Hotkey
```

#### Overview

Defines the hotkey struct, which describes the hotkey design logic such as the key combination, trigger conditions, and callback handling. Applications can register and manage custom hotkeys.

**Since**: 14

**Related module**: [input](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input)

**Header file**: [oh_input_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h)

**Related APIs**:

| Name | Description |
| --- | --- |
| [OH_Input_CreateHotkey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createhotkey) | Creates a hotkey object. You can call [OH_Input_DestroyHotkey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroyhotkey) to destroy a hotkey object. |
| [OH_Input_DestroyHotkey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroyhotkey) | Destroys a hotkey object. |
