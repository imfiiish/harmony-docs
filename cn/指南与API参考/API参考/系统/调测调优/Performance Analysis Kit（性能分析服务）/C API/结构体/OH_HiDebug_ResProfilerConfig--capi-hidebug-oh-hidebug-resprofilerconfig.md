---
title: "OH_HiDebug_ResProfilerConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-oh-hidebug-resprofilerconfig
fileName: capi-hidebug-oh-hidebug-resprofilerconfig
lang: cn
section: "指南与API参考 > API参考 > 系统 > 调测调优 > Performance Analysis Kit（性能分析服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# OH_HiDebug_ResProfilerConfig

```
typedef struct OH_HiDebug_ResProfilerConfig {...} OH_HiDebug_ResProfilerConfig
```

#### 概述

定义资源采集配置结构体类型。

**起始版本：** 24

**相关模块：** [HiDebug](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug)

**所在头文件：** [hidebug_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t maxDuration | 最大采集时长，取值范围为 [1, 3600]，单位为秒。 传入参数超出取值范围，接口将返回错误码[HIDEBUG_RES_PROF_INVALID_MAX_DURATION](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_errorcode)。 **起始版本：** 24 |
| uint32_t filterSize | 过滤大小，取值范围为 [1, 4294967295]，单位为字节。 传入参数超出取值范围，接口将返回错误码[HIDEBUG_RES_PROF_INVALID_FILTER_SIZE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_errorcode)。 **起始版本：** 24 |
| uint32_t maxStackDepth | 最大栈追踪深度，取值范围为 [0, 30]，单位为帧。建议根据实际需求设置合适的栈深度，深度越大采集开销越大。 传入参数超出取值范围，接口将返回错误码[HIDEBUG_RES_PROF_INVALID_MAX_STACK_DEPTH](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_errorcode)。 **起始版本：** 24 |
| uint32_t statisticsInterval | 统计间隔，取值范围为 [0, 3600]，单位为秒。 传入参数超出取值范围，接口将返回错误码[HIDEBUG_RES_PROF_INVALID_STATISTICS_INTERVAL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_errorcode)。 **起始版本：** 24 |
| uint32_t sampleInterval | 采样大小，取值范围为 [384, 4294967295]，单位为字节。 在采样模式下，如果内存分配大小小于等于采样大小，则概率性采样，否则全量采样。 传入参数超出取值范围，接口将返回错误码[HIDEBUG_RES_PROF_INVALID_SAMPLE_INTERVAL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_errorcode)。 **起始版本：** 24 |
