---
title: "HiDebug_SystemMemInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-hidebug-systemmeminfo
fileName: capi-hidebug-hidebug-systemmeminfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 调测调优 > Performance Analysis Kit（性能分析服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# HiDebug_SystemMemInfo

```
typedef struct HiDebug_SystemMemInfo {...} HiDebug_SystemMemInfo
```

#### 概述

系统内存信息结构类型定义。用于获取系统内存的总量、空闲量、可用量等关键信息，适用于系统性能分析、内存监控、故障诊断等场景，帮助开发者了解系统内存使用状况，优化内存管理策略。

**起始版本：** 12

**相关模块：** [HiDebug](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug)

**所在头文件：** [hidebug_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hidebug-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t totalMem | 系统总的内存，以KB为单位。 |
| uint32_t freeMem | 系统空闲的内存，以KB为单位。 |
| uint32_t availableMem | 系统可用的内存，以KB为单位。 |
