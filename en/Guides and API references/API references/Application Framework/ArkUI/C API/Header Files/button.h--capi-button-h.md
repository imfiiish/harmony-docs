---
title: "button.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-button-h
fileName: capi-button-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:58:53"
---
# button.h

#### Overview

Defines **Button** node types for **NativeNode** APIs.

**File to include:** <arkui/node_attributes/button.h>

**Library:** libace_ndk.z.so

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Since:** 12

**Related module:** [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Sample:** [NativeTypeSample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NativeTypeSample)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_ButtonType](#arkui_buttontype) | ArkUI_ButtonType | Enumerates the button types. |

#### Enum Description

#### ArkUI_ButtonType

```
enum ArkUI_ButtonType
```

**Description**

Enumerates the button types.

**Since:** 12

| Value | Description |
| --- | --- |
| ARKUI_BUTTON_TYPE_NORMAL = 0 | Normal button (without rounded corners by default). |
| ARKUI_BUTTON_TYPE_CAPSULE = 1 | Capsule-type button (the round corner is half of the height by default). |
| ARKUI_BUTTON_TYPE_CIRCLE = 2 | Circle button. |
| ARKUI_BUTTON_ROUNDED_RECTANGLE = 8 | Rounded rectangle button. **Since:** 19 |
