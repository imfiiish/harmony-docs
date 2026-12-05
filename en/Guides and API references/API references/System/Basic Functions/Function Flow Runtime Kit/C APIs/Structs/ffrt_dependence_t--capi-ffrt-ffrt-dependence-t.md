---
title: "ffrt_dependence_t"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-dependence-t
fileName: capi-ffrt-ffrt-dependence-t
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Structs"
updated: "2026-12-02 12:02:20"
---
# ffrt_dependence_t

```
typedef struct {...} ffrt_dependence_t
```

#### Overview

Dependency data item structure, used to describe a single dependency relationship between tasks.

**Since**: 10

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

**Header file**: [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [ffrt_dependence_type_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h#ffrt_dependence_type_t) type | Dependency type. |
| const void* ptr | Dependency pointer. It points to the data for a data dependency, and points to the task handle for a task dependency. |
