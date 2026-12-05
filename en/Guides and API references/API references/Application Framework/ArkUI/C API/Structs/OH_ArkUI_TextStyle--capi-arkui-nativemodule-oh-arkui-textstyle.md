---
title: "OH_ArkUI_TextStyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textstyle
fileName: capi-arkui-nativemodule-oh-arkui-textstyle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_TextStyle

```
typedef struct OH_ArkUI_TextStyle OH_ArkUI_TextStyle
```

#### Overview

Defines a text font style, which is used to set attributes such as the font color, size, and style of text. It is applicable to scenarios where text display effects need to be customized.

Call [OH_ArkUI_TextStyle_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_textstyle_create) to create a text font style object.

Call [OH_ArkUI_TextStyle_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_textstyle_destroy) to destroy the text font style object. After destruction, do not call the **OH_ArkUI_TextStyle_SetXXX** series APIs.

After the object is created successfully, call the **OH_ArkUI_TextStyle_SetXXX** series APIs to set specific styles. If creation fails, do not call the **SetXXX** series APIs. For example, call [OH_ArkUI_TextStyle_SetFontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_textstyle_setfontcolor) to set the font color.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
