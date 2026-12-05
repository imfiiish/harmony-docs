---
title: "ffrt_cond_t"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt-ffrt-cond-t
fileName: capi-ffrt-ffrt-cond-t
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Function Flow Runtime Kit（任务并发调度服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# ffrt_cond_t

```
typedef struct {...} ffrt_cond_t
```

#### 概述

条件变量结构体，用于存储条件变量的内部数据。

**起始版本：** 10

**相关模块：** [FFRT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ffrt)

**所在头文件：** [type_def.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-type-def-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t storage[(ffrt_cond_storage_size + sizeof(uint32_t) - 1) / sizeof(uint32_t)] | 条件变量的内部存储。请勿直接访问，通过ffrt_cond_*等接口管理。 |
