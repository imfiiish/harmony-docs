---
title: "Http_Request"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-request
fileName: capi-netstack-http-request
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Http_Request

```
typedef struct Http_Request {...} Http_Request
```

#### Overview

Defines an HTTP request.

**Since**: 20

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [net_http_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t requestId | ID of an HTTP request. |
| char *url | Pointer to the HTTP request URL. |
| [Http_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-requestoptions) *options | Pointer to the HTTP request configuration. For details, see [Http_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-requestoptions). |
