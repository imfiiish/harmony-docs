---
title: "ArkUI_GridItemSize"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-griditemsize
fileName: capi-arkui-nativemodule-arkui-griditemsize
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# ArkUI_GridItemSize

```
typedef struct {...} ArkUI_GridItemSize
```

#### Overview

Defines the return value for the [OH_ArkUI_GridLayoutOptions_RegisterGetIrregularSizeByIndexCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-grid-h#oh_arkui_gridlayoutoptions_registergetirregularsizebyindexcallback) callback in **Grid** layout options, which is used to specify the row span and column span for an irregular grid item at the specified index.

**Since**: 22

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [grid.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-grid-h)

**Sample**: [native_type_sample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NativeTypeSample)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t rowSpan | Number of rows occupied by a grid item, which is used to set the span of the grid item in the row direction. Value range: [1, +∞). If set to **0**, the value **1** is used. In a horizontal grid layout, if the value exceeds the actual number of rows, the actual number of rows is used. |
| uint32_t columnSpan | Number of columns occupied by a grid item, which is used to set the span of the grid item in the column direction. Value range: [1, +∞). If set to **0**, the value **1** is used. In a vertical grid layout, if the value exceeds the actual number of columns, the actual number of columns is used. |
