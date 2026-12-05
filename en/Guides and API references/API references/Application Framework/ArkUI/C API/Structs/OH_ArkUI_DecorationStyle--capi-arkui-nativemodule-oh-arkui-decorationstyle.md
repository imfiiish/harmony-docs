---
title: "OH_ArkUI_DecorationStyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-decorationstyle
fileName: capi-arkui-nativemodule-oh-arkui-decorationstyle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_DecorationStyle

```
typedef struct OH_ArkUI_DecorationStyle OH_ArkUI_DecorationStyle
```

#### Overview

Defines a text decoration style, supporting decorative line effects such as underline and strikethrough for text. It applies to scenarios where the appearance of text decorative lines needs to be customized, helping you flexibly control the type, color, and style of text decorative lines.

Call [OH_ArkUI_DecorationStyle_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_decorationstyle_create) to create a text decoration style object.

After the object is created, call the **OH_ArkUI_DecorationStyle_SetXXX** series APIs to set specific styles. For example, call [OH_ArkUI_DecorationStyle_SetTextDecorationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_decorationstyle_settextdecorationtype) to set the decorative line type.

After the object is used, call [OH_ArkUI_DecorationStyle_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_decorationstyle_destroy) to destroy it.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
