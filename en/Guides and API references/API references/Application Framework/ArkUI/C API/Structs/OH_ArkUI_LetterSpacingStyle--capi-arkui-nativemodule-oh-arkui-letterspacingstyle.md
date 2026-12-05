---
title: "OH_ArkUI_LetterSpacingStyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-letterspacingstyle
fileName: capi-arkui-nativemodule-oh-arkui-letterspacingstyle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_LetterSpacingStyle

```
typedef struct OH_ArkUI_LetterSpacingStyle OH_ArkUI_LetterSpacingStyle
```

#### Overview

Defines a letter spacing style, which is used to set the letter spacing of text to optimize the layout effect. It applies to scenarios where text is too densely arranged and difficult to read and the letter spacing needs to be adjusted, improving text readability and layout aesthetics.

Call [OH_ArkUI_LetterSpacingStyle_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_letterspacingstyle_create) to create a letter spacing style object.

After the object is created, call [OH_ArkUI_LetterSpacingStyle_SetLetterSpacing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_letterspacingstyle_setletterspacing) to set the specific letter spacing value. For details about the value selection principle, see the description of this API.

Call [OH_ArkUI_LetterSpacingStyle_GetLetterSpacing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_letterspacingstyle_getletterspacing) to obtain the letter spacing value.

When the object is no longer used, call [OH_ArkUI_LetterSpacingStyle_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_letterspacingstyle_destroy) to destroy it. If creation fails, do not call the preceding APIs.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
