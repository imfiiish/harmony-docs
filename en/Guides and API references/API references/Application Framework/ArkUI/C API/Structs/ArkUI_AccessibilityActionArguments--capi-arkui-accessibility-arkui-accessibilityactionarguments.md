---
title: "ArkUI_AccessibilityActionArguments"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityactionarguments
fileName: capi-arkui-accessibility-arkui-accessibilityactionarguments
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_AccessibilityActionArguments

```
typedef struct ArkUI_AccessibilityActionArguments ArkUI_AccessibilityActionArguments
```

#### Overview

Sets the arguments of accessibility actions. When an accessibility action is performed, this struct is used to transfer additional context information required by the action to the accessibility service. It is suitable for scenarios where you need to precisely describe the details of an accessibility action to the accessibility service, such as screen reader announcements in custom components, operation parameter transfer in assistant services, and interactions triggered by voice assistants.

**Since**: 13

**Related module**: [ArkUI_Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility)

**Header file**: [native_interface_accessibility.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-accessibility-h)
