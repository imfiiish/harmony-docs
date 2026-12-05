---
title: "OH_ArkUI_CustomSpan"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-customspan
fileName: capi-arkui-nativemodule-oh-arkui-customspan
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_CustomSpan

```
typedef struct OH_ArkUI_CustomSpan OH_ArkUI_CustomSpan
```

#### Overview

Defines a custom span, which is used to implement custom measurement and drawing capabilities in a styled string. A custom span determines its placeholder size through the measurement callback and draws custom content in the corresponding area through the drawing callback, thereby embedding custom graphic elements into rich text.

Call [OH_ArkUI_CustomSpan_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_customspan_create) to create a custom span object.

After the object is created, call [OH_ArkUI_CustomSpan_RegisterOnMeasureCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_customspan_registeronmeasurecallback) to register the measurement callback.

Call [OH_ArkUI_CustomSpan_RegisterOnDrawCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_customspan_registerondrawcallback) to register the drawing callback.

Call [OH_ArkUI_CustomSpan_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_customspan_destroy) to destroy the custom span object.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
