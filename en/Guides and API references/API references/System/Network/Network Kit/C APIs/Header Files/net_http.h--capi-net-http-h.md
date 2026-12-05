---
title: "net_http.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-h
fileName: capi-net-http-h
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:38"
---
# net_http.h

#### Overview

Defines the APIs of the HTTP request module.

**File to include:** <network/netstack/net_http.h>

**Library**: libnet_http.so

**System capability**: SystemCapability.Communication.NetStack

**Since**: 20

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [Http_Headers *OH_Http_CreateHeaders(void)](#oh_http_createheaders) | Creates an HTTP request or response header. |
| [void OH_Http_DestroyHeaders(Http_Headers **headers)](#oh_http_destroyheaders) | Destroys an HTTP request or response header. |
| [uint32_t OH_Http_SetHeaderValue(struct Http_Headers *headers, const char *name, const char *value)](#oh_http_setheadervalue) | Sets the key-value pairs of an HTTP request or response header. |
| [Http_HeaderValue *OH_Http_GetHeaderValue(Http_Headers *headers, const char *name)](#oh_http_getheadervalue) | Obtains the value of an HTTP request or response header based on the specified key. |
| [Http_HeaderEntry *OH_Http_GetHeaderEntries(Http_Headers *headers)](#oh_http_getheaderentries) | Obtains all key-value pairs from an HTTP request or response header. |
| [void OH_Http_DestroyHeaderEntries(Http_HeaderEntry **headerEntry)](#oh_http_destroyheaderentries) | Destroys all key-value pairs obtained from **OH_Http_GetHeaderEntries**. |
| [Http_Request *OH_Http_CreateRequest(const char *url)](#oh_http_createrequest) | Creates an HTTP request. |
| [int OH_Http_Request(Http_Request *request, Http_ResponseCallback callback, Http_EventsHandler handler)](#oh_http_request) | Initiates an HTTP request. |
| [void OH_Http_Destroy(struct Http_Request **request)](#oh_http_destroy) | Destroys an HTTP request. |

#### Function Description

#### OH_Http_CreateHeaders()

```
Http_Headers *OH_Http_CreateHeaders(void)
```

**Overview**

Creates an HTTP request or response header.

You are advised to call [OH_Http_DestroyHeaders](#oh_http_destroyheaders) to destroy the HTTP request or response header and clear resources after the HTTP request is complete.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 20

**Return value**

| Type | Description |
| --- | --- |
| [Http_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headers) * | Pointer to the HTTP request or response header. |

#### OH_Http_DestroyHeaders()

```
void OH_Http_DestroyHeaders(Http_Headers **headers)
```

**Overview**

Destroys an HTTP request or response header.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [Http_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headers) **headers | HTTP request or response header to be destroyed. The header is generated using **OH_Http_CreateHeaders**. |

#### OH_Http_SetHeaderValue()

```
uint32_t OH_Http_SetHeaderValue(struct Http_Headers *headers, const char *name, const char *value)
```

**Overview**

Sets the key-value pairs of an HTTP request or response header.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [struct Http_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headers) *headers | Pointer to **Http_Headers**. |
| const char *name | Key name. |
| const char *value | Key value. |

**Return value**

| Type | Description |
| --- | --- |
| uint32_t | A status code of the uint32_t type. **0**: Success. **401**: Parameter error. **2300027**: Insufficient memory. |

#### OH_Http_GetHeaderValue()

```
Http_HeaderValue *OH_Http_GetHeaderValue(Http_Headers *headers, const char *name)
```

**Overview**

Obtains the value of an HTTP request or response header based on the specified key.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [Http_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headers) *headers | Pointer to **Http_Headers**. |
| const char *name | Key name. |

**Return value**

| Type | Description |
| --- | --- |
| [Http_HeaderValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headervalue) * | Pointer to **Http_HeaderValue**. |

#### OH_Http_GetHeaderEntries()

```
Http_HeaderEntry *OH_Http_GetHeaderEntries(Http_Headers *headers)
```

**Overview**

Obtains all key-value pairs from an HTTP request or response header.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [Http_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headers) *headers | Pointer to **Http_Headers**. |

**Return value**

| Type | Description |
| --- | --- |
| [Http_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headerentry) * | Pointer to **Http_HeaderEntry**. |

#### OH_Http_DestroyHeaderEntries()

```
void OH_Http_DestroyHeaderEntries(Http_HeaderEntry **headerEntry)
```

**Overview**

Destroys all key-value pairs obtained from **OH_Http_GetHeaderEntries**.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [Http_HeaderEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-headerentry) **headerEntry | Pointer to **Http_HeaderEntry**, which is obtained through **OH_Http_GetHeaderEntries**. |

#### OH_Http_CreateRequest()

```
Http_Request *OH_Http_CreateRequest(const char *url)
```

**Overview**

Creates an HTTP request.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| const char *url | Request URL. |

**Return value**

| Type | Description |
| --- | --- |
| [Http_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-request) * | Pointer to **Http_Request**. |

#### OH_Http_Request()

```
int OH_Http_Request(Http_Request *request, Http_ResponseCallback callback, Http_EventsHandler handler)
```

**Overview**

Initiates an HTTP request.

You are advised to call [OH_Http_Destroy](#oh_http_destroy) to interrupt the HTTP request after the HTTP request receives a response and the response is processed.

**System capability**: SystemCapability.Communication.NetStack

**Required permission**: ohos.permission.INTERNET

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [Http_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-request) *request | Pointer to **Http_Request**. |
| [Http_ResponseCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-type-h#http_responsecallback) callback | HTTP response callback. |
| [Http_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-eventshandler) handler | HTTP event handler. |

**Return value**

| Type | Description |
| --- | --- |
| int | **0** if the operation is successful; an error code otherwise. For details about the error code description, see **Http_ErrCode**. **Http_ResponseCallback** also carries **errCode**, indicating that the operation is successful but server communication is abnormal due to some reasons. For details, see **Http_ErrCode**. |

#### OH_Http_Destroy()

```
void OH_Http_Destroy(struct Http_Request **request)
```

**Overview**

Stops the HTTP request.

**System capability**: SystemCapability.Communication.NetStack

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [struct Http_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-request) **request | Pointer to the request to be interrupted, which is a pointer to **Http_Request**. For details, see [Http_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-request). |
