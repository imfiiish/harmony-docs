---
title: "Http_Response"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-response
fileName: capi-netstack-http-response
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Http_Response

```
typedef struct Http_Response {...} Http_Response
```

#### Overview

Defines the structure of HTTP responses.

**Since**: 20

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_http_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Http_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-buffer) body | HTTP response data. For details, see [Http_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-buffer). |
| [Http_ResponseCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_responsecode) responseCode | HTTP response code. For details, see [Http_ResponseCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_responsecode). |
| [Http_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headers) *headers | Pointer to the HTTP response header. For details, see [Http_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headers). |
| char *cookies | Pointer to the HTTP response cookies. |
| [Http_PerformanceTiming](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-performancetiming) *performanceTiming | Pointer to the HTTP response timing. For details, see [Http_PerformanceTiming](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-performancetiming). |

#### Member Functions

| Name | Description |
| --- | --- |
| [void (*destroyResponse)(struct Http_Response **response)](#destroyresponse) | Callback function for destroying an HTTP response. |

#### Member Function Description

#### destroyResponse()

```
void (*destroyResponse)(struct Http_Response **response)
```

**Description**

Callback function for destroying an HTTP response.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| struct [Http_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-response) **response | Pointer to the HTTP response to be destroyed. For details, see [Http_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-response). |
