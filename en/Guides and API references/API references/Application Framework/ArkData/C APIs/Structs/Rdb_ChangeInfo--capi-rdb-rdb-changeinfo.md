---
title: "Rdb_ChangeInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-changeinfo
fileName: capi-rdb-rdb-changeinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:58:04"
---
# Rdb_ChangeInfo

```
typedef struct Rdb_ChangeInfo {...} Rdb_ChangeInfo
```

#### Overview

Defines a struct for the details about the device-cloud sync process.

**Since**: 11

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int version | Used to uniquely identify the version of the **Rdb_ChangeInfo** struct. |
| const char* tableName | Name of the table with data changes. |
| int ChangeType | Type of the changed data. The value **0** indicates data changes, and **1** indicates asset attachment changes. |
| [Rdb_KeyInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-keyinfo) inserted | Location where data is inserted. If the primary key of the table is of the string type, it is the value of the primary key. Otherwise, it is the row number of the inserted data. |
| [Rdb_KeyInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-keyinfo) updated | Location where data is updated. If the primary key of the table is of the string type, it is the value of the primary key. Otherwise, it is the row number of the updated data. |
| [Rdb_KeyInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-keyinfo) deleted | Location where data is deleted. If the primary key of the table is of the string type, it is the value of the primary key. Otherwise, it is the row number of the deleted data. |
