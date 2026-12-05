---
title: "Http_HeaderValue"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headervalue
fileName: capi-netstack-http-headervalue
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Http_HeaderValue

```
typedef struct Http_HeaderValue {...} Http_HeaderValue
```

#### Overview

Defines the type of a mapped value in a request or response header.

**Since**: 20

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_http_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *value | Value of a key-value pair in the header. |
| struct Http_HeaderValue *next | Pointer to Pointer to the next **Http_HeaderValue**. |
