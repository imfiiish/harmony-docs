---
title: "HMS_FAST_SortData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--hms-fast-sortdata
fileName: fast-kit--hms-fast-sortdata
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# HMS_FAST_SortData

#### Overview

This section describes a contiguous memory data block to be sorted.

**System capability:** SystemCapability.FAST.Core

**Since:** 26.0.0

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

**Header file:** [fast_utils_algorithm.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-utils-algorithm-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| size_t [sizeOf](#sizeof) | Size of a single element in the contiguous memory container. |
| size_t [length](#length) | Number of elements in the contiguous memory container. |
| [HMS_FAST_SortElementPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortelementptr) [data](#data) | Pointer to the starting address of the contiguous memory to be sorted. |

#### Struct Member Variable Description

#### sizeOf

```
size_t HMS_FAST_SortData::sizeOf
```

**Description**

Size of a single element in the contiguous memory container pointed to by **data**.

#### length

```
size_t HMS_FAST_SortData::length
```

**Description**

Number of elements in the contiguous memory container pointed to by **data**.

#### data

```
HMS_FAST_SortElementPtr HMS_FAST_SortData::data
```

**Description**

Pointer to the starting address of the contiguous memory to be sorted.
