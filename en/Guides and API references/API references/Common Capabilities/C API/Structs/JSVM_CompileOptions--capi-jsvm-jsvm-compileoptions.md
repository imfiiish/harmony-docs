---
title: "JSVM_CompileOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-compileoptions
fileName: capi-jsvm-jsvm-compileoptions
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_CompileOptions

```
typedef struct {...} JSVM_CompileOptions
```

#### Overview

Defines a struct that represents the type of the elements in **options** of [OH_JSVM_CompileScriptWithOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-h#oh_jsvm_compilescriptwithoptions).

**Usage scenario:** Used when custom compilation configuration is required for JS scripts, for example, setting the compilation optimization level, enabling debug information, and configuring the module resolution policy.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 12

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [JSVM_CompileOptionId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h#jsvm_compileoptionid) id | Compilation option ID. |
| content | Union of the compilation option value corresponding to the ID. |
| content.ptr | Pointer to the compilation option value. |
| content.num | Used to store the compilation option value of the integer type. |
| content.boolean | Used to store the compilation option value of the Boolean type. |
