---
title: "Print_Margin"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-margin
fileName: capi-oh-print-print-margin
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:37"
---
# Print_Margin

```
typedef struct {...} Print_Margin
```

#### Overview

Represents the margin information of a printed page. You can set the margins in the left, top, right, and bottom directions to control the print content area. This API can be used to precisely control the distance between the content and the paper edge during printing. Proper margin settings can prevent content overflow or clipping.

**Since**: 12

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t leftMargin | Left margin, in millimeters. The value must be greater than **0**. |
| uint32_t topMargin | Top margin, in millimeters. The value must be greater than **0**. |
| uint32_t rightMargin | Right margin, in millimeters. The value must be greater than **0**. |
| uint32_t bottomMargin | Bottom margin, in millimeters. The value must be greater than **0**. |
