---
title: "ArkUI_AccessibleGridItemInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessiblegriditeminfo
fileName: capi-arkui-accessibility-arkui-accessiblegriditeminfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_AccessibleGridItemInfo

```
typedef struct {...} ArkUI_AccessibleGridItemInfo
```

#### Overview

Describes the accessibility attributes of a grid item in a grid component. This struct provides information such as the position, span, and selected state of a grid item to the accessibility service, enabling the accessibility service to obtain the layout information of the grid item.

**Since**: 13

**Related module**: [ArkUI_Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility)

**Header file**: [native_interface_accessibility.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-accessibility-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool heading | Whether the item is a heading. **true** for heading, **false** for non-heading. |
| bool selected | Whether the item is selected. **true** for selected, **false** for unselected. |
| int32_t columnIndex | Column index. The value is an integer greater than or equal to 0. The setting does not take effect when 0 or a negative number is passed in. |
| int32_t rowIndex | Row index. The value is an integer greater than or equal to 0. The setting does not take effect when 0 or a negative number is passed in. |
| int32_t columnSpan | Column span. The value is an integer greater than 0. The setting does not take effect when 0 or a negative number is passed in. |
| int32_t rowSpan | Row span. The value is an integer greater than 0. The setting does not take effect when 0 or a negative number is passed in. |
