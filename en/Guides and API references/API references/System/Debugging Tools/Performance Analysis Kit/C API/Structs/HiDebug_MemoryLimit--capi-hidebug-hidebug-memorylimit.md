---
title: "HiDebug_MemoryLimit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-memorylimit
fileName: capi-hidebug-hidebug-memorylimit
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# HiDebug_MemoryLimit

```
typedef struct HiDebug_MemoryLimit {...} HiDebug_MemoryLimit
```

#### Overview

Defines the struct for the memory limit of the application process.

**Since**: 12

**Related module**: [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug)

**Header file**: [hidebug_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t rssLimit | Limit on the physical memory size of the application process, in KB. Currently, the system does not limit the physical memory size of the process. However, the available physical memory of the process cannot exceed the maximum physical memory of the device. You can call [OH_HiDebug_GetSystemMemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-h#oh_hidebug_getsystemmeminfo) to obtain the physical memory usage of the device. |
| uint64_t vssLimit | Limit on the virtual set size, in KB. |
