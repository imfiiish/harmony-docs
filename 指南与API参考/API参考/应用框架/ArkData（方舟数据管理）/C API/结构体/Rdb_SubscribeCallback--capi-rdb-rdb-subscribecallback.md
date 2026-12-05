---
title: "Rdb_SubscribeCallback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-subscribecallback
fileName: capi-rdb-rdb-subscribecallback
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkData（方舟数据管理） > C API > 结构体"
updated: "2026-11-30 07:21:38"
---
# Rdb_SubscribeCallback

```
typedef union Rdb_SubscribeCallback {...} Rdb_SubscribeCallback
```

#### 概述

表示回调函数。

**起始版本：** 11

**相关模块：** [RDB](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb)

**所在头文件：** [relational_store.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rdb_DetailsObserver](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h#rdb_detailsobserver) detailsObserver | 端云数据更改事件的细节的回调函数。 |
| [Rdb_BriefObserver](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h#rdb_briefobserver) briefObserver | 端云数据更改事件的回调函数。 |
