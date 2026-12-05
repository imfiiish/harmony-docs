---
title: "ffrt_dependence_t"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt-ffrt-dependence-t
fileName: capi-ffrt-ffrt-dependence-t
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Function Flow Runtime Kit（任务并发调度服务） > C API > 结构体"
updated: "2026-11-30 07:26:12"
---
# ffrt_dependence_t

```
typedef struct {...} ffrt_dependence_t
```

#### 概述

依赖数据项结构，用于描述任务间的单个依赖关系。

**起始版本：** 10

**相关模块：** [FFRT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt)

**所在头文件：** [type_def.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-type-def-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [ffrt_dependence_type_t](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-type-def-h#ffrt_dependence_type_t) type | 依赖类型。 |
| const void* ptr | 依赖指针。数据依赖时指向数据，任务依赖时指向任务句柄。 |
