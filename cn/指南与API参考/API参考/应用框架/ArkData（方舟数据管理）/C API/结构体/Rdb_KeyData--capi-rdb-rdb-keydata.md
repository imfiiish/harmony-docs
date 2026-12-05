---
title: "Rdb_KeyData"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb-rdb-keydata
fileName: capi-rdb-rdb-keydata
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkData（方舟数据管理） > C API > 结构体"
updated: "2026-11-30 07:21:12"
---
# Rdb_KeyData

```
union Rdb_KeyData { ... } *data
```

#### 概述

存放变化的具体数据。

**起始版本：** 11

**相关模块：** [RDB](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-rdb)

**所在头文件：** [relational_store.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-relational-store-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint64_t integer | 存放uint64_t类型的数据。 |
| double real | 存放double类型的数据。 |
| const char* text | 存放字符串类型的数据。 |
