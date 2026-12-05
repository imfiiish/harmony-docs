---
title: "OH_ArkUI_BaselineOffsetStyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle
fileName: capi-arkui-nativemodule-oh-arkui-baselineoffsetstyle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_BaselineOffsetStyle

```
typedef struct OH_ArkUI_BaselineOffsetStyle OH_ArkUI_BaselineOffsetStyle
```

#### Overview

Defines a baseline offset style, which is used to set the baseline offset of text in a styled string so that the text moves up or down relative to the baseline in the vertical direction, thereby achieving special typesetting effects such as superscripts and subscripts. The baseline offset style takes effect for the styled string only after a style object is created and the offset value is set.

Call [OH_ArkUI_BaselineOffsetStyle_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_baselineoffsetstyle_create) to create a baseline offset style object.

After the object is created, call [OH_ArkUI_BaselineOffsetStyle_SetBaselineOffset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_baselineoffsetstyle_setbaselineoffset) to set the baseline offset value.

Call [OH_ArkUI_BaselineOffsetStyle_GetBaselineOffset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_baselineoffsetstyle_getbaselineoffset) to obtain the baseline offset value.

After the object is used, call [OH_ArkUI_BaselineOffsetStyle_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_baselineoffsetstyle_destroy) to destroy it.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
