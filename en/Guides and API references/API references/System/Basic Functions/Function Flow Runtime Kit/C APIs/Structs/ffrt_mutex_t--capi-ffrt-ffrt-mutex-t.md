---
title: "ffrt_mutex_t"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-mutex-t
fileName: capi-ffrt-ffrt-mutex-t
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Structs"
updated: "2026-12-02 12:02:40"
---
# ffrt_mutex_t

```
typedef struct {...} ffrt_mutex_t
```

#### Overview

Mutex structure, used to store the internal data of a mutex.

**Since**: 10

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

**Header file**: [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t storage[(ffrt_mutex_storage_size + sizeof(uint32_t) - 1) / sizeof(uint32_t)] | Internal storage of the mutex. Do not access it directly. Manage it through APIs such as **ffrt_mutex_***. |
