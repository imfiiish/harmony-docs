---
title: "fast_utils_algorithm.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-utils-algorithm-8h
fileName: fast-kit-fast-utils-algorithm-8h
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 12:02:43"
---
# fast_utils_algorithm.h

#### Overview

General-purpose algorithm utility header file, currently providing data structures and function definitions related to sorting.

**File to include:** <FASTKit/fast_utils_algorithm.h>

**Library:** libfast_utils.so

**System capability:** SystemCapability.FAST.Core

**Since:** 26.0.0

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--hms-fast-sortdata) | Describes a contiguous memory data block to be sorted. |

#### Type Definitions

| Name | Description |
| --- | --- |
| typedef struct [HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--hms-fast-sortdata) [HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortdata) | Describes a contiguous memory data block to be sorted. |
| typedef void* [HMS_FAST_SortElementPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortelementptr) | Opaque pointer type of a single element in a generic container. |
| typedef const void* [HMS_FAST_SortElementConstPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortelementconstptr) | Const opaque pointer type of a single element in a generic container. |
| typedef int32_t(*[HMS_FAST_Sort_CompFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sort_compfunc)) ([HMS_FAST_SortElementConstPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortelementconstptr) first, [HMS_FAST_SortElementConstPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortelementconstptr) second) | Defines the callback function pointer type for a custom comparison function. |

#### Functions

| Name | Description |
| --- | --- |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Algo_Sort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_algo_sort) ([HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--hms-fast-sortdata) *data, [HMS_FAST_Sort_CompFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sort_compfunc) comp) | Fully sorts an array of arbitrary type using a custom comparison function. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Algo_PartialSortAt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_algo_partialsortat) ([HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--hms-fast-sortdata) *data, size_t offset, size_t count, [HMS_FAST_Sort_CompFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sort_compfunc) comp) | Performs an in-place partial sort on an array, making the specified range correspond to a sorted segment. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Algo_NaturalSort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_algo_naturalsort) ([HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--hms-fast-sortdata) *data, int32_t ascend) | Sorts an array of UTF-8 strings using natural language rules. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Algo_NaturalPartialSortAt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_algo_naturalpartialsortat) ([HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit--hms-fast-sortdata) *data, size_t offset, size_t count, int32_t ascend) | Partially sorts an array of UTF-8 strings using natural language rules, making the specified range correspond to a sorted segment. |
