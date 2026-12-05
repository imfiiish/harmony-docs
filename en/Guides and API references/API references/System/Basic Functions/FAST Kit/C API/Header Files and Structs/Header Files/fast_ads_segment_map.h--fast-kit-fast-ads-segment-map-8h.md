---
title: "fast_ads_segment_map.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-ads-segment-map-8h
fileName: fast-kit-fast-ads-segment-map-8h
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 12:02:43"
---
# fast_ads_segment_map.h

#### Overview

This file defines data structures and functions related to a Segment Map.

**File to include**: <FASTKit/fast_ads_segment_map.h>

**Library:** libfast_ads.so

**System capability:** SystemCapability.FAST.Core

**Since:** 6.0.2(22)

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

#### Summary

#### Types

| Name | Description |
| --- | --- |
| typedef enum [FAST_SegmentMapQueryType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapquerytype-1) [FAST_SegmentMapQueryType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapquerytype) | Query types supported by a Segment Map. |
| typedef enum [FAST_SegmentMapUpdateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapupdatetype-1) [FAST_SegmentMapUpdateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapupdatetype) | Update types supported by a Segment Map. |
| typedef struct [FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) [FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) | Opaque configuration of a Segment Map. |
| typedef void * [FAST_SegmentMapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmaphandle) | Handle to a Segment Map. |

#### Enums

| Name | Description |
| --- | --- |
| [FAST_SegmentMapQueryType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapquerytype-1) { [FAST_SEGMENTMAP_QUERY_TYPE_SUM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast) = 0, [FAST_SEGMENTMAP_QUERY_TYPE_MIN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast) = 1, [FAST_SEGMENTMAP_QUERY_TYPE_MAX](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast) = 2 } | Enumerates the query types supported by a Segment Map. |
| [FAST_SegmentMapUpdateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapupdatetype-1) { [FAST_SEGMENTMAP_UPDATE_TYPE_SET](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast) = 0, [FAST_SEGMENTMAP_UPDATE_TYPE_ADD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast) = 1, [FAST_SEGMENTMAP_UPDATE_TYPE_SUB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast) = 2 } | Enumerates the update types supported by a Segment Map. |

#### Functions

| Name | Description |
| --- | --- |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_CreateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_createconfig) ([FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) **config) | Creates the opaque configuration of a Segment Map. |
| FAST_EXPORT void [HMS_FAST_SegmentMap_DestroyConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_destroyconfig) ([FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) *config) | Destroys the opaque configuration of a Segment Map. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_SetQueryType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_setquerytype) ([FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) *config, [FAST_SegmentMapQueryType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapquerytype-1) type) | Sets the query type in the opaque configuration of a Segment Map. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_SetUpdateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_setupdatetype) ([FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) *config, [FAST_SegmentMapUpdateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapupdatetype-1) type) | Sets the update type in the opaque configuration of a Segment Map. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_create) ([FAST_SegmentMapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmaphandle) *handle, size_t size, const int32_t *array, [FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) *config) | Creates a Segment Map. |
| FAST_EXPORT void [HMS_FAST_SegmentMap_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_destroy) ([FAST_SegmentMapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmaphandle) handle) | Destroys a Segment Map instance and deallocates memory. Calling this function again after destruction is considered undefined behavior. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_Update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_update) ([FAST_SegmentMapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmaphandle) handle, size_t left, size_t right, int32_t value) | Performs a range update (value assignment, addition, or subtraction) on a Segment Map based on the configuration. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_query) ([FAST_SegmentMapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmaphandle) handle, size_t left, size_t right, int32_t *result) | Performs a range query on a Segment Map to return statistics like the maximum, minimum, or sum based on the configuration. |
