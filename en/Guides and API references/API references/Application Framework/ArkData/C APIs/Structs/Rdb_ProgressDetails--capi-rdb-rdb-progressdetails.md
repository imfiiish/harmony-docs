---
title: "Rdb_ProgressDetails"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-progressdetails
fileName: capi-rdb-rdb-progressdetails
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:58:29"
---
# Rdb_ProgressDetails

```
typedef struct Rdb_ProgressDetails {...} Rdb_ProgressDetails
```

#### Overview

Defines a struct for statistics of the overall device-cloud sync (upload and download) tasks of an RDB store.

**Since**: 11

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int version | Version of the **Rdb_ProgressDetails** struct. |
| int schedule | Device-cloud sync process. |
| int code | Status code of the device-cloud sync process. |
| int32_t tableLength | Number of the tables synced between the device and cloud. |
