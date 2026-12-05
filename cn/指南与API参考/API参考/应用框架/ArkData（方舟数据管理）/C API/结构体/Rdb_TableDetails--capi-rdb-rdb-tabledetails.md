---
title: "Rdb_TableDetails"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-tabledetails
fileName: capi-rdb-rdb-tabledetails
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkData（方舟数据管理） > C API > 结构体"
updated: "2026-11-30 07:21:51"
---
# Rdb_TableDetails

```
typedef struct Rdb_TableDetails {...} Rdb_TableDetails
```

#### 概述

描述数据库表执行端云同步任务上传和下载的统计信息。

**起始版本：** 11

**相关模块：** [RDB](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb)

**所在头文件：** [relational_store.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char* table | 数据库表名。 |
| [Rdb_Statistic](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-statistic) upload | 表示数据库表中端云同步上传过程的统计信息。 |
| [Rdb_Statistic](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-statistic) download | 表示数据库表中端云同步下载过程的统计信息。 |
