---
title: "ArkUI_Context"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-context
fileName: capi-arkui-nativemodule-arkui-context
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:56:32"
---
# ArkUI_Context

```
typedef struct ArkUI_Context ArkUI_Context
```

#### Overview

Defines an ArkUI native UI context instance object, used to represent the UIContext of the page where the component is located. Its pointer type is [ArkUI_ContextHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-context8h). You can obtain the corresponding context through [OH_ArkUI_GetContextByNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_getcontextbynode) and use it as the context input parameter of the APIs for drag operations, animations, and UI task scheduling.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [common_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-type-h)
