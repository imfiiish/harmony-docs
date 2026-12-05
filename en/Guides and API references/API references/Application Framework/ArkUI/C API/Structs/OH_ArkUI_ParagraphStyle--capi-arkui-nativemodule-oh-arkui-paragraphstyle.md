---
title: "OH_ArkUI_ParagraphStyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-paragraphstyle
fileName: capi-arkui-nativemodule-oh-arkui-paragraphstyle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_ParagraphStyle

```
typedef struct OH_ArkUI_ParagraphStyle OH_ArkUI_ParagraphStyle
```

#### Overview

Defines a paragraph style for uniformly setting the text alignment, line break, truncation, and other layout behaviors when building rich text paragraphs. It applies to scenarios that require fine-grained layout control over paragraphs, for example, setting the paragraph alignment in a rich text editor, and controlling the line break and truncation of long text in a news reader.

Call [OH_ArkUI_ParagraphStyle_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_paragraphstyle_create) to create the corresponding paragraph style object.

Call [OH_ArkUI_ParagraphStyle_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_paragraphstyle_destroy) to destroy the paragraph style object.

After the object is created, call the **OH_ArkUI_ParagraphStyle_SetXXX** series APIs to set specific styles, for example, call [OH_ArkUI_ParagraphStyle_SetTextAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_paragraphstyle_settextalign) to set the text alignment. If the object fails to be created (a null pointer is returned) or the object has been destroyed, calling the **SetXXX** series APIs will not take effect.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
