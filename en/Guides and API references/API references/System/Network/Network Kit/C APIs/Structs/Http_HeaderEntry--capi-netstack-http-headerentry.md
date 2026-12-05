---
title: "Http_HeaderEntry"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headerentry
fileName: capi-netstack-http-headerentry
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Http_HeaderEntry

```
typedef struct Http_HeaderEntry {...} Http_HeaderEntry
```

#### Overview

Defines all key-value pairs in the request or response header.

**Since**: 20

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_http_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *key | Key in the request or response header. |
| [Http_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headervalue) *value | Value of the key in the request or response header. For details, see [Http_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headervalue). |
| struct Http_HeaderEntry *next | Pointer to Pointer to the next **Http_HeaderEntry**. |
