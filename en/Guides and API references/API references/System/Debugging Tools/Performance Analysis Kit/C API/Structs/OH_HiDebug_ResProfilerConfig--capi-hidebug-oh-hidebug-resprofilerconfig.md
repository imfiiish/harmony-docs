---
title: "OH_HiDebug_ResProfilerConfig"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-oh-hidebug-resprofilerconfig
fileName: capi-hidebug-oh-hidebug-resprofilerconfig
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# OH_HiDebug_ResProfilerConfig

```
typedef struct OH_HiDebug_ResProfilerConfig {...} OH_HiDebug_ResProfilerConfig
```

#### Overview

Defines a struct for the resource collection configurations.

**Since**: 24

**Related module**: [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug)

**Header file**: [hidebug_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t maxDuration | Maximum collection duration, in seconds. The value range is [1, 3600]. If the value of the input parameter is out of the value range, the API returns the error code [HIDEBUG_RES_PROF_INVALID_MAX_DURATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_errorcode). **Since**: 24 |
| uint32_t filterSize | Filter size, in bytes. The value range is [1, 4294967295]. If the value of the input parameter is out of the value range, the API returns the error code [HIDEBUG_RES_PROF_INVALID_FILTER_SIZE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_errorcode). **Since**: 24 |
| uint32_t maxStackDepth | Maximum stack trace depth, with a value range of [0, 30], in frames. It is recommended to set an appropriate stack depth based on actual requirements. A greater depth incurs higher collection overhead. If the input parameter is out of range, the API returns error code [HIDEBUG_RES_PROF_INVALID_MAX_STACK_DEPTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_errorcode). **Since**: 24 |
| uint32_t statisticsInterval | Statistical interval, in seconds. The value range is [0, 3600]. If the value of the input parameter is out of the value range, the API returns the error code [HIDEBUG_RES_PROF_INVALID_STATISTICS_INTERVAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_errorcode). **Since**: 24 |
| uint32_t sampleInterval | Sampling size, in bytes. The value range is [384, 4294967295]. In sampling mode, if the allocated memory size is less than or equal to the sampling size, probabilistic sampling is performed. Otherwise, full sampling is performed. If the value of the input parameter is out of the range, the API returns the error code [HIDEBUG_RES_PROF_INVALID_SAMPLE_INTERVAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_errorcode). **Since**: 24 |
