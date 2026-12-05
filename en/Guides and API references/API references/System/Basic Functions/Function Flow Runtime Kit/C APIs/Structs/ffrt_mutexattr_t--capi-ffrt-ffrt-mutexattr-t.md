---
title: "ffrt_mutexattr_t"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutexattr-t
fileName: capi-ffrt-ffrt-mutexattr-t
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Structs"
updated: "2026-12-02 12:02:33"
---
# ffrt_mutexattr_t

```
typedef struct {...} ffrt_mutexattr_t
```

#### Overview

Mutex attribute structure, used to store the attribute information of a mutex.

**Since**: 10

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

**Header file**: [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| long storage | Internal storage of the mutex attribute. Do not access it directly. Initialize it using [ffrt_mutexattr_init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h#ffrt_mutexattr_init). |
