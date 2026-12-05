---
title: "OH_Http_Interceptor_Headers"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-interceptor-headers
fileName: capi-netstack-http-interceptor-headers
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_Http_Interceptor_Headers

```
typedef struct OH_Http_Interceptor_Headers {
    char *data;
    struct OH_Http_Interceptor_Headers *next;
} OH_Http_Interceptor_Headers;
```

#### Overview

Defines a struct for the request/response header information of the interceptor.

**Since**: 24

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [http_interceptor_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-interceptor-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *data | Pointer to the request/response header information of the interceptor. |
| struct OH_Http_Interceptor_Headers *next | Pointer to the next header information. |
