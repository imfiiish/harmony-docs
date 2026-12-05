---
title: "OH_ArkUI_TextController"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textcontroller
fileName: capi-arkui-nativemodule-oh-arkui-textcontroller
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# OH_ArkUI_TextController

```
typedef struct OH_ArkUI_TextController OH_ArkUI_TextController
```

#### Overview

Defines a text component controller, which is used to control and interact with the text component on the native side. You can create a controller object through [OH_ArkUI_TextController_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#oh_arkui_textcontroller_create). When the object is created, you must call [OH_ArkUI_TextController_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h#oh_arkui_textcontroller_destroy) to destroy it and release resources after use. The two must be used in pairs; otherwise, memory leaks will occur. After the controller is created, you can use APIs such as [OH_ArkUI_TextController_SetStyledString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#oh_arkui_textcontroller_setstyledstring) to set the styled string of the text component, implementing dynamic management and style control of the text content. This is applicable to scenarios where the text component needs to be operated at the native layer.

**Since**: 26.0.0

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [text.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h)
