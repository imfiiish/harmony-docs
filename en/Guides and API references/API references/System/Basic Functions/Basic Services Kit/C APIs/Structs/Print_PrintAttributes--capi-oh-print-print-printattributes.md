---
title: "Print_PrintAttributes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-printattributes
fileName: capi-oh-print-print-printattributes
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Print_PrintAttributes

```
typedef struct {...} Print_PrintAttributes
```

#### Overview

Represents the print attributes to be configured in a print task, including the print range, paper size, margin, number of copies, duplex mode, color mode, print orientation, and print options. This API can be used to perform refined control over the print output.

**Since**: 13

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Print_Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-range) pageRange | Page range. |
| [Print_PageSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-pagesize) pageSize | Page size. |
| [Print_Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-margin) pageMargin | Page margin. |
| uint32_t copyNumber | Number of copies. The value must be greater than or equal to 1. |
| uint32_t duplexMode | Duplex mode. For details about the valid values, see [Print_DuplexMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_duplexmode). |
| uint32_t colorMode | Color mode. For details about the valid values, see [Print_ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_colormode). |
| bool isSequential | Whether pages are printed in sequential order. The value **true** indicates that pages are printed in sequential order, and **false** indicates that pages are printed in reverse order. |
| bool isLandscape | Whether pages are printed in landscape mode. The value **true** indicates that pages are printed in landscape mode, and **false** indicates that pages are printed in portrait mode. |
| bool hasOption | Whether the printing has an option flag. The value **true** indicates that the printing has an option flag (the options field is valid), and **false** indicates the opposite (the options field is invalid). |
| char options[256] | Print options, which are used to pass additional printing configuration parameters. This parameter is valid only when **hasOption** is set to **true**. The value can contain a maximum of 255 characters. |
