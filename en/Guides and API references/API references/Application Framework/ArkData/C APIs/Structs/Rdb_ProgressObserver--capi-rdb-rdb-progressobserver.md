---
title: "Rdb_ProgressObserver"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-progressobserver
fileName: capi-rdb-rdb-progressobserver
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:58:34"
---
# Rdb_ProgressObserver

```
typedef struct Rdb_ProgressObserver {...} Rdb_ProgressObserver
```

#### Overview

Defines a struct for the observer for the device-cloud sync progress.

**Since**: 11

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| void* context | Context of the device-cloud sync progress observer. |
| [Rdb_ProgressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h#rdb_progresscallback) callback | Callback used to return the device-cloud sync progress. |
