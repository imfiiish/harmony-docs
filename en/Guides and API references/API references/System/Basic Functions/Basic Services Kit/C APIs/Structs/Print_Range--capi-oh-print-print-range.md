---
title: "Print_Range"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-range
fileName: capi-oh-print-print-range
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:40"
---
# Print_Range

```
typedef struct {...} Print_Range
```

#### Overview

Represents the print range, which is used to specify the page range in a print task. You can use startPage and endPage to specify consecutive pages, or use pagesArray and pagesArrayLen to specify an array of non-consecutive pages to be printed.

**Since**: 13

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t startPage | Start page number for printing. The page number starts from 1. The value must be a valid page number in the document and must be less than or equal to the value of **endPage**. |
| uint32_t endPage | End page number for printing. The page number starts from 1. The value must be a valid page number in the document and must be greater than or equal to the value of **startPage**. |
| uint32_t pagesArrayLen | Length of the page array. The value must be the same as the actual number of elements in **pagesArray**. This parameter is valid only when **pagesArray** is not null. |
| uint32_t* pagesArray | Page array. Each element in the array indicates a page to be printed. The page number starts from 1. The value must be a valid page number in the document. The array length is determined by **pagesArrayLen**. |
