---
title: "OH_ArkUI_UrlStyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-urlstyle
fileName: capi-arkui-nativemodule-oh-arkui-urlstyle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_UrlStyle

```
typedef struct OH_ArkUI_UrlStyle OH_ArkUI_UrlStyle
```

#### Overview

Defines a URL style used to set a tappable URL effect for text in a styled string. It applies to scenarios where interactive links need to be embedded in text content, improving text interactivity and user experience.

Call [OH_ArkUI_UrlStyle_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_urlstyle_create) to create a URL style object.

Call [OH_ArkUI_UrlStyle_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_urlstyle_destroy) to destroy the URL style object.

After creating the URL style object, call [OH_ArkUI_UrlStyle_SetUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_urlstyle_seturl) to set the URL.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
