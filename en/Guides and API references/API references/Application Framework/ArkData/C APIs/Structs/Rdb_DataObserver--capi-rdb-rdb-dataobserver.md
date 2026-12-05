---
title: "Rdb_DataObserver"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-dataobserver
fileName: capi-rdb-rdb-dataobserver
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:58:16"
---
# Rdb_DataObserver

```
typedef struct Rdb_DataObserver {...} Rdb_DataObserver
```

#### Overview

Defines a struct for the data observer.

**Since**: 11

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| void* context | Pointer to the context of the data observer. |
| [Rdb_SubscribeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-subscribecallback) callback | Callback used to return the result. |
