---
title: "Rdb_SubscribeCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-subscribecallback
fileName: capi-rdb-rdb-subscribecallback
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:58:13"
---
# Rdb_SubscribeCallback

```
typedef union Rdb_SubscribeCallback {...} Rdb_SubscribeCallback
```

#### Overview

Defines a callback used to return the subscribed event.

**Since**: 11

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rdb_DetailsObserver](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h#rdb_detailsobserver) detailsObserver | Callback used to return the details about the device-cloud data change. |
| [Rdb_BriefObserver](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h#rdb_briefobserver) briefObserver | Callback used to return the device-cloud data change event. |
