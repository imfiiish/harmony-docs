---
title: "OH_ArkUI_SpanStyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-spanstyle
fileName: capi-arkui-nativemodule-oh-arkui-spanstyle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_SpanStyle

```
typedef struct OH_ArkUI_SpanStyle OH_ArkUI_SpanStyle
```

#### Overview

Defines a styled string style object, which is used to set style effects for text within a specified range of a styled string. It supports flexible combination of multiple style types and precise range specification, and is suitable for scenarios where different styles need to be applied to different segments of the same styled string to achieve rich text effects, for example, using different colors and font sizes for different message segments in a chat application, setting different styles for titles and body text in a news reader, and highlighting key content in a note-taking application.

Call [OH_ArkUI_SpanStyle_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_spanstyle_create) to create a styled string style object.

Call [OH_ArkUI_SpanStyle_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_spanstyle_destroy) to destroy the styled string style object.

After the object is created, call [OH_ArkUI_SpanStyle_SetStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_spanstyle_setstart) and [OH_ArkUI_SpanStyle_SetLength](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_spanstyle_setlength) to specify the range to which the style applies.

Call the **OH_ArkUI_SpanStyle_SetXXXStyle** series APIs to set the specific styles to take effect. The range specification and style settings must be used together for the styles to take effect within the specified range.

For example, call [OH_ArkUI_SpanStyle_SetTextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_spanstyle_settextstyle) to set the font style effect. The configured **SpanStyle** must be added to the styled string to take effect.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
