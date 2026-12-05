---
title: "ArkUI_AccessibleRect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessiblerect
fileName: capi-arkui-accessibility-arkui-accessiblerect
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:09"
---
# ArkUI_AccessibleRect

```
typedef struct {...} ArkUI_AccessibleRect
```

#### Overview

Provides the coordinate position of the rectangular area of a node on a screen. This struct is used to describe the bounding rectangle of an accessibility node, define the visible area of the node on the screen through the coordinates of the upper-left and lower-right corners, and support the accessibility service in obtaining the position and size information of the node.

**Since**: 13

**Related module**: [ArkUI_Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility)

**Header file**: [native_interface_accessibility.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-accessibility-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t leftTopX | X-coordinate of the upper left corner. Unit: px. |
| int32_t leftTopY | Y-coordinate of the upper left corner. Unit: px. |
| int32_t rightBottomX | X-coordinate of the lower right corner. Unit: px. |
| int32_t rightBottomY | Y-coordinate of the lower right corner. Unit: px. |
