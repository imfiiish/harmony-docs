---
title: "Rdb_ProgressObserver"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-progressobserver
fileName: capi-rdb-rdb-progressobserver
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkData（方舟数据管理） > C API > 结构体"
updated: "2026-11-30 07:21:58"
---
# Rdb_ProgressObserver

```
typedef struct Rdb_ProgressObserver {...} Rdb_ProgressObserver
```

#### 概述

端云同步进度观察者。

**起始版本：** 11

**相关模块：** [RDB](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb)

**所在头文件：** [relational_store.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| void* context | 端云同步进度观察者的上下文。 |
| [Rdb_ProgressCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h#rdb_progresscallback) callback | 端云同步进度观察者的回调函数。 |
