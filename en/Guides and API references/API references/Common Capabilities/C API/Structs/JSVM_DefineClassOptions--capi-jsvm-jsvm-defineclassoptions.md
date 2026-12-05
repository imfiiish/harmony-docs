---
title: "JSVM_DefineClassOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-defineclassoptions
fileName: capi-jsvm-jsvm-defineclassoptions
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_DefineClassOptions

```
typedef struct {...} JSVM_DefineClassOptions
```

#### Overview

Defines the options of a class.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 18

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [JSVM_DefineClassOptionsId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h#jsvm_defineclassoptionsid) id | Option ID of a class. |
| content | Union of the option value of a class corresponding to the ID. |
| content.ptr | Pointer to the class option value. |
| content.num | Used to store the class option value of the integer type. |
| content.boolean | Used to store the class option value of the Boolean type. |
