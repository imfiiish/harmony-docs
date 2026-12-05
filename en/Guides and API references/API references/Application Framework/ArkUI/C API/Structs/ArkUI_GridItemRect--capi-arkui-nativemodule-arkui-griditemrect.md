---
title: "ArkUI_GridItemRect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-griditemrect
fileName: capi-arkui-nativemodule-arkui-griditemrect
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# ArkUI_GridItemRect

```
typedef struct {...} ArkUI_GridItemRect
```

#### Overview

Defines the return value for the [OH_ArkUI_GridLayoutOptions_RegisterGetRectByIndexCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-grid-h#oh_arkui_gridlayoutoptions_registergetrectbyindexcallback) callback in **Grid** layout options, which is used to specify the start row, start column, row span, and column span for the grid item in **Grid** at the specified index.

**Since**: 22

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [grid.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-grid-h)

**Sample**: [native_type_sample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NativeTypeSample)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t rowStart | Start row of a grid item in **Grid**, which is counted from 0. |
| uint32_t columnStart | Start column of a grid item in **Grid**, which is counted from 0. |
| uint32_t rowSpan | Number of rows occupied by a grid item. |
| uint32_t columnSpan | Number of columns occupied by a grid item. |
