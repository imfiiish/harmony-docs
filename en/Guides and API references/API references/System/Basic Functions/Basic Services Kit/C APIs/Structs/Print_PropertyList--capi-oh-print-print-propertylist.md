---
title: "Print_PropertyList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-propertylist
fileName: capi-oh-print-print-propertylist
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Print_PropertyList

```
typedef struct {...} Print_PropertyList
```

#### Overview

Defines a printer property list, which is used to store and manage printer properties. You can access and operate printer properties in batches by using the property count and the pointer to the property array. **count** indicates the number of properties, and **list** is a pointer to the property array. The two parameters together indicate a complete set of printer properties, which is applicable to scenarios where multiple printer properties need to be queried or set.

**Since**: 12

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t count | Number of properties. The value must be the same as the actual number of elements in the property array to which **list** points. |
| [Print_Property](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-property) *list | Pointer to the property array, which is used to store printer properties. This parameter must be used together with **count**. The array length is specified by **count**. |
