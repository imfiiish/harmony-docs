---
title: "OH_Http_Interceptor_Response"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-interceptor-response
fileName: capi-netstack-http-interceptor-response
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_Http_Interceptor_Response

```
typedef struct OH_Http_Interceptor_Response {
    Http_Buffer body;
    Http_ResponseCode responseCode;
    OH_Http_Interceptor_Headers *headers;
    Http_PerformanceTiming performanceTiming;
} OH_Http_Interceptor_Response;
```

#### Overview

Defines a struct for the HTTP response data packet of the interceptor.

**Since**: 24

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [http_interceptor_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-interceptor-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| Http_Buffer body | Response body. For details, see [Http_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-buffer). |
| Http_ResponseCode responseCode | Response status code. For details, see [Http_ResponseCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_responsecode). |
| OH_Http_Interceptor_Headers *headers | HTTP response header. For details, see [OH_Http_Interceptor_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-interceptor-headers). |
| Http_PerformanceTiming performanceTiming | Response performance information. For details, see [Http_PerformanceTiming](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-performancetiming). |
