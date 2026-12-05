---
title: "OH_Rdb_Store"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-oh-rdb-store
fileName: capi-rdb-oh-rdb-store
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkData（方舟数据管理） > C API > 结构体"
updated: "2026-11-30 07:20:41"
---
# OH_Rdb_Store

```
typedef struct OH_Rdb_Store {...} OH_Rdb_Store
```

#### 概述

表示数据库实例。需通过[OH_Rdb_GetOrOpen](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h#oh_rdb_getoropen)或[OH_Rdb_CreateOrOpen](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h#oh_rdb_createoropen)等函数获得。

**起始版本：** 10

**相关模块：** [RDB](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb)

**所在头文件：** [relational_store.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int64_t id | OH_Rdb_Store结构体的唯一标识符。 |
