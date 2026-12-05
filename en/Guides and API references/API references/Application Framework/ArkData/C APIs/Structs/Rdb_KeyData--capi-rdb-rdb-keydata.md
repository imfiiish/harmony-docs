---
title: "Rdb_KeyData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-rdb-keydata
fileName: capi-rdb-rdb-keydata
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:57:57"
---
# Rdb_KeyData

```
union Rdb_KeyData { ... } *data
```

#### Overview

Stores the changed data.

**Since**: 11

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [relational_store.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t integer | Data of the uint64_t type. |
| double real | Data of the double type. |
| const char* text | Data of the string type. |
