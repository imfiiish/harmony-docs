---
title: "OH_Rdb_Config"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-config
fileName: capi-rdb-oh-rdb-config
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:57:20"
---
# OH_Rdb_Config

```
typedef struct  {...} OH_Rdb_Config
```

#### Overview

Defines the RDB store configuration.

**Since**: 10

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int selfSize | Size of the struct. |
| const char* dataBaseDir | Directory of the database file. The full path consists of **dataBaseDir** and **storeName**, and its total length cannot exceed 1024 characters. It cannot be empty. |
| const char* storeName | Database name. It cannot be empty and cannot contain the path separator /. |
| const char* bundleName | Application bundle name. It cannot be empty. |
| const char* moduleName | Application module name. It cannot be empty. |
| bool isEncrypt | Whether to encrypt the RDB store. The value **true** means to encrypt the RDB store; the value **false** means the opposite. |
| int securityLevel | Database security level [OH_Rdb_SecurityLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h#oh_rdb_securitylevel). |
| int area | Database security area level [Rdb_SecurityArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h#rdb_securityarea) **Since:** 11 |
