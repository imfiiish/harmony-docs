---
title: "Rdb_KeyInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-keyinfo
fileName: capi-rdb-rdb-keyinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:57:51"
---
# Rdb_KeyInfo

```
typedef struct Rdb_KeyInfo {...} Rdb_KeyInfo
```

#### Overview

Defines a struct for the primary key or number of the row that changes.

**Since**: 11

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int count | Number of the changed primary keys or row numbers. |
| int type | [OH_ColumnType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-data-value-h#oh_columntype) of the primary key or row number. |
| [Rdb_KeyData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-keydata)* data | Specific data that has changed. |
