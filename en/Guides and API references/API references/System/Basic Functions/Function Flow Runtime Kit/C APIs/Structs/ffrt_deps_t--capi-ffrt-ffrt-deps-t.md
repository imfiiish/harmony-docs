---
title: "ffrt_deps_t"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-deps-t
fileName: capi-ffrt-ffrt-deps-t
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Structs"
updated: "2026-12-02 12:02:24"
---
# ffrt_deps_t

```
typedef struct {...} ffrt_deps_t
```

#### Overview

Dependency structure, used to store the dependency list of a task.

**Since**: 10

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

**Header file**: [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t len | Number of dependencies. |
| const [ffrt_dependence_t*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-dependence-t) items | Array of dependency data. |
