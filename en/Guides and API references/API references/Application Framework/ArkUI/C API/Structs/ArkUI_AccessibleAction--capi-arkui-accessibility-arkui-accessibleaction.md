---
title: "ArkUI_AccessibleAction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibleaction
fileName: capi-arkui-accessibility-arkui-accessibleaction
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:09"
---
# ArkUI_AccessibleAction

```
typedef struct {...} ArkUI_AccessibleAction
```

#### Overview

Defines an accessibility action. This struct describes the accessibility actions supported by a component. You can use this struct to define an action type (**actionType**) and the corresponding action description (**description**), so that the accessibility service can announce the executable action to users. It enables the accessibility service to present to users the actions that can be performed on a node (such as tap, long-pressing, and scroll), and provides text descriptions of the actions to help users understand their meanings.

**Since**: 13

**Related module**: [ArkUI_Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility)

**Header file**: [native_interface_accessibility.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-accessibility-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [ArkUI_Accessibility_ActionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-accessibility-h#arkui_accessibility_actiontype) actionType | Accessibility action type. |
| const char* description | Pointer to the description of the accessibility action. |
