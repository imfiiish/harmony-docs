---
title: "ffrt_deps_t"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt-ffrt-deps-t
fileName: capi-ffrt-ffrt-deps-t
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Function Flow Runtime Kit（任务并发调度服务） > C API > 结构体"
updated: "2026-11-30 07:26:16"
---
# ffrt_deps_t

```
typedef struct {...} ffrt_deps_t
```

#### 概述

依赖结构体，用于保存任务的依赖列表。

**起始版本：** 10

**相关模块：** [FFRT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt)

**所在头文件：** [type_def.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-type-def-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t len | 依赖数量。 |
| const [ffrt_dependence_t*](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt-ffrt-dependence-t) items | 依赖数据数组。 |
