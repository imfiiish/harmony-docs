---
title: "ffrt_rwlockattr_t"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-rwlockattr-t
fileName: capi-ffrt-ffrt-rwlockattr-t
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Structs"
updated: "2026-12-02 12:02:37"
---
# ffrt_rwlockattr_t

```
typedef struct {...} ffrt_rwlockattr_t
```

#### Overview

Read-write lock attribute structure, used to store the attribute information of a read-write lock.

**Since**: 18

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

**Header file**: [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| long storage | Internal storage of the read-write lock attributes. Do not access it directly, as direct access may invalidate the read-write lock attributes. |
