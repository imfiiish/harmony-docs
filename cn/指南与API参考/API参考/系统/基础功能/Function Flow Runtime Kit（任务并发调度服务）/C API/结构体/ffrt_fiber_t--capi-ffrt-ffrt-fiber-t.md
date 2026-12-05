---
title: "ffrt_fiber_t"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt-ffrt-fiber-t
fileName: capi-ffrt-ffrt-fiber-t
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Function Flow Runtime Kit（任务并发调度服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# ffrt_fiber_t

```
typedef struct {...} ffrt_fiber_t
```

#### 概述

纤程结构体，用于存储纤程执行上下文。

**起始版本：** 20

**相关模块：** [FFRT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt)

**所在头文件：** [type_def.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-type-def-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uintptr_t storage[ffrt_fiber_storage_size] | 纤程执行上下文的内部存储。请勿直接访问，通过[ffrt_fiber_init](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-fiber-h#ffrt_fiber_init)初始化，通过[ffrt_fiber_switch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-fiber-h#ffrt_fiber_switch)切换。 |
