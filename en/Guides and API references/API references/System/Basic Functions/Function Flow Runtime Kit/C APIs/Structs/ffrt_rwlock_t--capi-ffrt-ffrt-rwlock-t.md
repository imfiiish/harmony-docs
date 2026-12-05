---
title: "ffrt_rwlock_t"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-rwlock-t
fileName: capi-ffrt-ffrt-rwlock-t
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Structs"
updated: "2026-12-02 12:02:40"
---
# ffrt_rwlock_t

```
typedef struct {...} ffrt_rwlock_t
```

#### Overview

Read-write lock structure, used to store the internal data of a read-write lock.

**Since**: 18

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

**Header file**: [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t storage[(ffrt_rwlock_storage_size + sizeof(uint32_t) - 1) / sizeof(uint32_t)] | Internal storage of the read-write lock. Do not access it directly. Manage it using APIs such as **ffrt_rwlock_***. |
