---
title: "Rdb_TableDetails"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-tabledetails
fileName: capi-rdb-rdb-tabledetails
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:58:25"
---
# Rdb_TableDetails

```
typedef struct Rdb_TableDetails {...} Rdb_TableDetails
```

#### Overview

Defines a struct for statistics of device-cloud upload and download tasks of a database table.

**Since**: 11

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* table | Database table name. |
| [Rdb_Statistic](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-statistic) upload | Statistics of the device-cloud upload tasks. |
| [Rdb_Statistic](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-statistic) download | Statistics of the device-cloud download tasks. |
