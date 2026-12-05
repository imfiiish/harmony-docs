---
title: "OH_ArkUI_LeadingMarginSpanDrawInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo
fileName: capi-arkui-nativemodule-oh-arkui-leadingmarginspandrawinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_LeadingMarginSpanDrawInfo

```
typedef struct OH_ArkUI_LeadingMarginSpanDrawInfo OH_ArkUI_LeadingMarginSpanDrawInfo
```

#### Overview

Defines the custom drawing information for leading margin indentation, including the drawing context information of the current line (such as the drawing area and offset). You can implement custom leading margin indentation drawing logic in the callback function based on this information. It is applicable to scenarios such as adding custom icons or decorative elements to the first line of a paragraph, or implementing special indentation styles, making paragraph layout more flexible and rich. For example, draw a bookmark icon for the first line of a paragraph in a reader application, or draw a custom indentation marker for a specific paragraph in a document editor.

Call [OH_ArkUI_LeadingMarginSpanDrawInfo_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_leadingmarginspandrawinfo_create) to create the corresponding custom drawing information object for leading margin indentation.

Call [OH_ArkUI_LeadingMarginSpanDrawInfo_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_leadingmarginspandrawinfo_destroy) to destroy the object.

This object is used in the callback function registered by [OH_ArkUI_ParagraphStyle_RegisterOnDrawLeadingMarginCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_paragraphstyle_registerondrawleadingmargincallback) to provide the drawing context of the current line and the custom drawing information object.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
