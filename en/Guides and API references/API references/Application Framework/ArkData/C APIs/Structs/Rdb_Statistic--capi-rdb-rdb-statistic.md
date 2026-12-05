---
title: "Rdb_Statistic"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-statistic
fileName: capi-rdb-rdb-statistic
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:58:23"
---
# Rdb_Statistic

```
typedef struct Rdb_Statistic {...} Rdb_Statistic
```

#### Overview

Defines a struct for the device-cloud sync statistics of a database table.

**Since**: 11

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int total | Total number of rows to be synced between the device and cloud in the database table. |
| int successful | Number of rows that are successfully synced between the device and cloud in the database table. |
| int failed | Number of rows that failed to be synced between the device and cloud in the database table. |
| int remained | Number of rows that are not executed for device-cloud sync in the database table. |
