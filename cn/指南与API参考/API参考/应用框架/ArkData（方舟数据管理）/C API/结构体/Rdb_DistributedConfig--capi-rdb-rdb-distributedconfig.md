---
title: "Rdb_DistributedConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-distributedconfig
fileName: capi-rdb-rdb-distributedconfig
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkData（方舟数据管理） > C API > 结构体"
updated: "2026-11-30 07:20:48"
---
# Rdb_DistributedConfig

```
typedef struct Rdb_DistributedConfig {...} Rdb_DistributedConfig
```

#### 概述

记录表的分布式配置信息。

**起始版本：** 11

**相关模块：** [RDB](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb)

**所在头文件：** [relational_store.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int version | 表示Rdb_DistributedConfig结构体的版本。 |
| bool isAutoSync | 表示该表是否支持端云自动同步。为true时，支持系统自动触发端云同步；为false时不支持系统自动触发端云同步，需要调用[OH_Rdb_CloudSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h#oh_rdb_cloudsync)接口触发端云同步。 |
