---
title: "ffrt_fiber_t"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-fiber-t
fileName: capi-ffrt-ffrt-fiber-t
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# ffrt_fiber_t

```
typedef struct {...} ffrt_fiber_t
```

#### Overview

Fiber structure, used to store the fiber execution context.

**Since**: 20

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

**Header file**: [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uintptr_t storage[ffrt_fiber_storage_size] | Internal storage of the fiber execution context. Do not access it directly. Initialize it using [ffrt_fiber_init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-fiber-h#ffrt_fiber_init), and switch it using [ffrt_fiber_switch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-fiber-h#ffrt_fiber_switch). |
