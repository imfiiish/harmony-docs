---
title: "ffrt_queue_attr_t"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-queue-attr-t
fileName: capi-ffrt-ffrt-queue-attr-t
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Structs"
updated: "2026-12-02 12:02:28"
---
# ffrt_queue_attr_t

```
typedef struct {...} ffrt_queue_attr_t
```

#### Overview

Queue attribute structure, used to store the attribute information of a queue.

**Since**: 10

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

**Header file**: [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t storage[(ffrt_queue_attr_storage_size + sizeof(uint32_t) - 1) / sizeof(uint32_t)] | Internal storage of the queue attribute. Do not access it directly. Manage the content using APIs such as [ffrt_queue_attr_init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-queue-h#ffrt_queue_attr_init) and **ffrt_queue_attr_set_***. |
