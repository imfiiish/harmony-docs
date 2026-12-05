---
title: "Print_PageSize"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-pagesize
fileName: capi-oh-print-print-pagesize
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:40"
---
# Print_PageSize

```
typedef struct {...} Print_PageSize
```

#### Overview

Represents the paper size in a print task, including key attributes such as the page ID, name, width, and height. This API can be used to specify or query paper specifications during printing configuration.

**Since**: 12

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *id | Unique ID of the paper size, which is used to distinguish different paper specifications. |
| char *name | Name of the paper size, for example, **A4** or **Letter**. |
| uint32_t width | Paper width, in mils (1 mil = 1/1000 inch). The value must be greater than **0**. |
| uint32_t height | Paper height, in mils (1 mil = 1/1000 inch). The value must be greater than **0**. |
