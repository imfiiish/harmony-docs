---
title: "HiDebug_SystemMemInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-systemmeminfo
fileName: capi-hidebug-hidebug-systemmeminfo
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# HiDebug_SystemMemInfo

```
typedef struct HiDebug_SystemMemInfo {...} HiDebug_SystemMemInfo
```

#### Overview

Defines the system memory information structure type. It is used to obtain key information such as the total, free, and available system memory, and is applicable to scenarios such as system performance analysis, memory monitoring, and fault diagnosis, helping developers understand system memory usage and optimize memory management strategies.

**Since**: 12

**Related module**: [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug)

**Header file**: [hidebug_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t totalMem | Total memory of the system, in KB. |
| uint32_t freeMem | Free memory of the system, in KB. |
| uint32_t availableMem | Available memory of the system, in KB. |
