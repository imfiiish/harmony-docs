---
title: "Rdb_KeyInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-keyinfo
fileName: capi-rdb-rdb-keyinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkData（方舟数据管理） > C API > 结构体"
updated: "2026-11-30 07:21:00"
---
# Rdb_KeyInfo

```
typedef struct Rdb_KeyInfo {...} Rdb_KeyInfo
```

#### 概述

描述发生变化的行的主键或者行号。

**起始版本：** 11

**相关模块：** [RDB](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb)

**所在头文件：** [relational_store.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int count | 表示发生变化的主键或者行号的数量。 |
| int type | 表示主键或行号的类型[OH_ColumnType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-data-value-h#oh_columntype)。 |
| [Rdb_KeyData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-keydata)* data | 存放发生变化的具体数据。 |
