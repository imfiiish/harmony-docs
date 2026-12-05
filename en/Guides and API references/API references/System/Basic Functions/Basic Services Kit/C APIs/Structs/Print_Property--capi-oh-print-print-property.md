---
title: "Print_Property"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-property
fileName: capi-oh-print-print-property
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Print_Property

```
typedef struct {...} Print_Property
```

#### Overview

Describes the printer properties in key-value pair format. You can use this struct to obtain or set printer properties.

**Since**: 12

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *key | Property key, which identifies the type of a printer property. The value must be a valid property name defined in the [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print) module. |
| char *value | Property value, which corresponds to the property key. The format and valid range of the value depend on the corresponding property key. |
