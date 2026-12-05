---
title: "Rdb_ChangeInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-changeinfo
fileName: capi-rdb-rdb-changeinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkData（方舟数据管理） > C API > 结构体"
updated: "2026-11-30 07:21:23"
---
# Rdb_ChangeInfo

```
typedef struct Rdb_ChangeInfo {...} Rdb_ChangeInfo
```

#### 概述

记录端云同步过程详情。

**起始版本：** 11

**相关模块：** [RDB](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb)

**所在头文件：** [relational_store.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int version | 用于唯一标识Rdb_ChangeInfo结构体的版本。 |
| const char* tableName | 表示发生变化的表的名称。 |
| int ChangeType | 表示发生变化的数据的类型。0表示数据发生变化，1表示资产附件发生变化。 |
| [Rdb_KeyInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-keyinfo) inserted | 记录插入数据的位置，如果该表的主键是string类型，该值是主键的值，否则该值表示插入数据的行号。 |
| [Rdb_KeyInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-keyinfo) updated | 记录更新数据的位置，如果该表的主键是string类型，该值是主键的值，否则该值表示更新数据的行号。 |
| [Rdb_KeyInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-keyinfo) deleted | 记录删除数据的位置，如果该表的主键是string类型，该值是主键的值，否则该值表示删除数据的行号。 |
