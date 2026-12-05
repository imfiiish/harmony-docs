---
title: "ArkUI_Context*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-context8h
fileName: capi-arkui-nativemodule-arkui-context8h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:56:53"
---
# ArkUI_Context*

```
typedef struct ArkUI_Context* ArkUI_ContextHandle
```

#### Overview

Defines a pointer to the ArkUI context instance object on the native side, used to represent the UIContext of the page where the component is located. You can obtain this pointer through [OH_ArkUI_GetContextByNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_getcontextbynode) or [OH_ArkUI_GetContextFromNapiValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-napi-h#oh_arkui_getcontextfromnapivalue) and use it as the context input parameter of APIs for UI task scheduling, animations, and focus control.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [common_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-type-h)
