---
title: "ffrt_cond_t"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-cond-t
fileName: capi-ffrt-ffrt-cond-t
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# ffrt_cond_t

```
typedef struct {...} ffrt_cond_t
```

#### Overview

Condition variable structure, used to store the internal data of a condition variable.

**Since**: 10

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

**Header file**: [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t storage[(ffrt_cond_storage_size + sizeof(uint32_t) - 1) / sizeof(uint32_t)] | Internal storage of the condition variable. Do not access it directly. Manage it using APIs such as **ffrt_cond_***. |
