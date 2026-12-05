---
title: "JSVM_CompileProfile"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-compileprofile
fileName: capi-jsvm-jsvm-compileprofile
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_CompileProfile

```
typedef const struct {...} JSVM_CompileProfile
```

#### Overview

Defines the compilation sampling file transferred together with **JSVM_COMPILE_COMPILE_PROFILE**.

**Use scenario**: Used for pre-compilation optimization during the second launch of an app to improve app startup speed and runtime performance. It applies to app scenarios that require startup performance optimization.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 12

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int *profile | Pointer to the compilation sampling file. |
| size_t length | Size of the compilation sampling file. |
