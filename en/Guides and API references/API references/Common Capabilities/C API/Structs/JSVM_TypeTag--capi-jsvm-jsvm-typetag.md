---
title: "JSVM_TypeTag"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-typetag
fileName: capi-jsvm-jsvm-typetag
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_TypeTag

```
typedef struct {...} JSVM_TypeTag
```

#### Overview

Defines the type tag, which is stored as a 128-bit value of two unsigned 64-bit integers. As a UUID, it can tag JavaScript objects to ensure that their types remain unchanged.

**Use scenario**: Used to tag and identify the type of JavaScript objects in cross-language interaction scenarios, such as C/C++ and JavaScript interaction.

**Features**: Provides a 128-bit unique identifier composed of two 64-bit integers, ensuring the uniqueness and accuracy of the identifier. It can be attached to JavaScript objects to implement type tagging and verification.

**Problem solved**: Solves the type identification problem of JavaScript objects in cross-language interaction. Prevents object type confusion or misidentification.

**Benefits**: Ensures that the type of JavaScript objects remains consistent, improving the type safety of cross-language interaction.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t lower | Lower 64 bits. |
| uint64_t upper | Upper 64 bits. |
