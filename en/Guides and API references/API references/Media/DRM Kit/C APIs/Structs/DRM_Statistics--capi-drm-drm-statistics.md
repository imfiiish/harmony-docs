---
title: "DRM_Statistics"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-drm-statistics
fileName: capi-drm-drm-statistics
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:54:03"
---
# DRM_Statistics

```
typedef struct DRM_Statistics {...} DRM_Statistics
```

#### Overview

Metric information of the MediaKeySystem.

**Since**: 11

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t statisticsCount | Number of metric information items, indicating the number of valid elements in the statisticsName and statisticsDescription arrays. The value ranges from 0 to MAX_STATISTICS_COUNT. |
| char statisticsName[MAX_STATISTICS_COUNT][MAX_STATISTICS_NAME_LEN] | Array of metric information names. Each row stores the name of a metric item, such as "DecryptionOperations" (number of decryption operations) and "KeySessions" (number of key sessions). The array dimensions are defined by the MAX_STATISTICS_COUNT and MAX_STATISTICS_NAME_LEN macros. |
| char statisticsDescription[MAX_STATISTICS_COUNT][MAX_STATISTICS_BUFFER_LEN] | Array of metric information descriptions. Each row stores the metric value corresponding to statisticsName. The description content usually contains numeric values, percentages, or statistical data in other formats. The array dimensions are defined by the MAX_STATISTICS_COUNT and MAX_STATISTICS_BUFFER_LEN macros. |
