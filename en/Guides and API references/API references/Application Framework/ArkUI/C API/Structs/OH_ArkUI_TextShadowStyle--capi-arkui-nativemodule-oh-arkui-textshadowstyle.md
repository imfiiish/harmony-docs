---
title: "OH_ArkUI_TextShadowStyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textshadowstyle
fileName: capi-arkui-nativemodule-oh-arkui-textshadowstyle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_TextShadowStyle

```
typedef struct OH_ArkUI_TextShadowStyle OH_ArkUI_TextShadowStyle
```

#### Overview

Defines a text shadow style, which includes attributes such as the shadow offset, blur radius, and color. It is used to add shadow effects to text, such as highlighting title text and enhancing text on a dark background.

Call [OH_ArkUI_TextShadowStyle_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_textshadowstyle_create) to create a text shadow style object.

Call [OH_ArkUI_TextShadowStyle_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_textshadowstyle_destroy) to destroy the text shadow style object.

After creating the text shadow style object, call [OH_ArkUI_TextShadowStyle_SetTextShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_textshadowstyle_settextshadow) to set the specific text shadow style.

Call [OH_ArkUI_TextShadowStyle_GetTextShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_textshadowstyle_gettextshadow) to obtain the text shadow style that has been set.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
