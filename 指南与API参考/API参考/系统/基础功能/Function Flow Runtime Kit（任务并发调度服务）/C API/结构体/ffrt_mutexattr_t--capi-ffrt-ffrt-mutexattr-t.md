---
title: "ffrt_mutexattr_t"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt-ffrt-mutexattr-t
fileName: capi-ffrt-ffrt-mutexattr-t
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Function Flow Runtime Kit（任务并发调度服务） > C API > 结构体"
updated: "2026-11-30 07:26:29"
---
# ffrt_mutexattr_t

```
typedef struct {...} ffrt_mutexattr_t
```

#### 概述

互斥锁属性结构体，用于存储互斥锁的属性信息。

**起始版本：** 10

**相关模块：** [FFRT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt)

**所在头文件：** [type_def.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-type-def-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| long storage | 互斥锁属性的内部存储。请勿直接访问，通过[ffrt_mutexattr_init](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mutex-h#ffrt_mutexattr_init)初始化。 |
