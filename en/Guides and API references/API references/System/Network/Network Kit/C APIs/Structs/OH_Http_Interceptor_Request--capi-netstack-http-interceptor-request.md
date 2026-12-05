---
title: "OH_Http_Interceptor_Request"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-interceptor-request
fileName: capi-netstack-http-interceptor-request
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_Http_Interceptor_Request

```
typedef struct OH_Http_Interceptor_Request {
    Http_Buffer url;
    Http_Buffer method;
    OH_Http_Interceptor_Headers *headers;
    Http_Buffer body;
} OH_Http_Interceptor_Request;
```

#### Overview

Defines a struct for the HTTP request data packet of the interceptor.

**Since**: 24

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [http_interceptor_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-interceptor-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| Http_Buffer url | Request URL. For details, see [Http_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-buffer). |
| Http_Buffer method | Request method. For details, see [Http_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-buffer). |
| OH_Http_Interceptor_Headers *headers | HTTP request header. For details, see [OH_Http_Interceptor_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-interceptor-headers). |
| Http_Buffer body | Request body. For details, see [Http_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-buffer). |
