---
title: "ArkUI_AccessibleGridInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessiblegridinfo
fileName: capi-arkui-accessibility-arkui-accessiblegridinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:09"
---
# ArkUI_AccessibleGridInfo

```
typedef struct {...} ArkUI_AccessibleGridInfo
```

#### Overview

Describes the overall layout attributes of a grid component. This struct is used to provide information such as the row count, column count, and selection mode of the grid component to the accessibility service, enabling the accessibility service to obtain the overall layout information of the grid.

**Since**: 13

**Related module**: [ArkUI_Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility)

**Header file**: [native_interface_accessibility.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-accessibility-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t rowCount | Number of rows in the grid. The value range is a positive integer greater than 0. If a non-positive integer is passed, the setting does not take effect. |
| int32_t columnCount | Number of columns in the grid. The value range is a positive integer greater than 0. If a non-positive integer is passed, the setting does not take effect. |
| int32_t selectionMode | Selection mode. The value **0** means that only one row in the grid is selected, and a non-zero value means that multiple rows in the grid are selected. |
