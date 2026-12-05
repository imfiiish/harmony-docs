---
title: "Rdb_DistributedConfig"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-distributedconfig
fileName: capi-rdb-rdb-distributedconfig
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:57:45"
---
# Rdb_DistributedConfig

```
typedef struct Rdb_DistributedConfig {...} Rdb_DistributedConfig
```

#### Overview

Defines a struct for distributed configuration of a table.

**Since**: 11

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int version | Version of the **Rdb_DistributedConfig** struct. |
| bool isAutoSync | Whether the table supports automatic device-cloud synchronization. If the value is **true**, the system automatically triggers device-cloud synchronization. If the value is **false**, the system does not automatically trigger device-cloud synchronization. In this case, you need to call [OH_Rdb_CloudSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h#oh_rdb_cloudsync) to trigger device-cloud synchronization. |
