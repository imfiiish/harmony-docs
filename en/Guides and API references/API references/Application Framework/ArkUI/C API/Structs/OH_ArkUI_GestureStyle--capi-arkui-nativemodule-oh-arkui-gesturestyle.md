---
title: "OH_ArkUI_GestureStyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-gesturestyle
fileName: capi-arkui-nativemodule-oh-arkui-gesturestyle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_GestureStyle

```
typedef struct OH_ArkUI_GestureStyle OH_ArkUI_GestureStyle
```

#### Overview

Defines a gesture style. It applies to scenarios where a gesture style needs to be configured and related event callbacks need to be received, making it easier for an application to manage gesture styles and event callbacks in a unified manner.

Call [OH_ArkUI_GestureStyle_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_gesturestyle_create) to create the corresponding gesture style object.

After the object is created, call the **OH_ArkUI_GestureStyle_RegisterOnXXXCallback** series APIs to register specific event callbacks, for example, call [OH_ArkUI_GestureStyle_RegisterOnClickCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_gesturestyle_registeronclickcallback) to register the click event callback.

After use, call [OH_ArkUI_GestureStyle_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_gesturestyle_destroy) to destroy the gesture style object.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
