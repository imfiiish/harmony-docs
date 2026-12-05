---
title: "JSVM_CodeCache"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-codecache
fileName: capi-jsvm-jsvm-codecache
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_CodeCache

```
typedef struct {...} JSVM_CodeCache
```

#### Overview

Defines a struct that represents the code cache when **id** is **JSVM_COMPILE_CODE_CACHE**.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 12

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t* cache | Cache address. |
| size_t length | Cache size. |
