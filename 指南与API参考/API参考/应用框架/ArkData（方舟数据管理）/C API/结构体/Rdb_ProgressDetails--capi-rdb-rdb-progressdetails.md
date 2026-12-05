---
title: "Rdb_ProgressDetails"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-progressdetails
fileName: capi-rdb-rdb-progressdetails
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkData（方舟数据管理） > C API > 结构体"
updated: "2026-11-30 07:21:54"
---
# Rdb_ProgressDetails

```
typedef struct Rdb_ProgressDetails {...} Rdb_ProgressDetails
```

#### 概述

描述数据库整体执行端云同步任务上传和下载的统计信息。

**起始版本：** 11

**相关模块：** [RDB](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb)

**所在头文件：** [relational_store.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int version | 表示Rdb_ProgressDetails结构体的版本。 |
| int schedule | 表示端云同步过程。 |
| int code | 表示端云同步过程的状态码。 |
| int32_t tableLength | 表示端云同步的表的数量。 |
