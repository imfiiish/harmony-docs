---
title: "Print_StringList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-stringlist
fileName: capi-oh-print-print-stringlist
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Print_StringList

```
typedef struct {...} Print_StringList
```

#### Overview

Represents a string list, which is used to transfer multiple strings in the print module. This struct uses the **count** field to record the number of strings and the **list** field to point to the string array. It can be used to transfer multiple strings in batches. For details about related APIs, see [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print).

**Since**: 12

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t count | String count, which indicates the number of elements in the **list** array. |
| char **list | Pointer to the string array. The number of elements in the array must be the same as the value of **count**. |
