---
title: "Rcp_Response"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response
fileName: _rcp___response
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_Response

#### Overview

Response to a network request.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) * [request](#request) | Request that triggers the creation of a response. |
| char * [effectiveUrl](#effectiveurl) | Valid URL used last time. |
| [Rcp_StatusCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_statuscode) [statusCode](#statuscode) | Response status code. |
| [Rcp_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_headers) * [headers](#headers) | Response header. |
| [Rcp_Buffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___buffer) [body](#body) | Response body. |
| [Rcp_DebugInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___debug_info) * [debugInfo](#debuginfo) | Debugging information about request/response processing. |
| [Rcp_TimeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___time_info) * [timeInfo](#timeinfo) | Response time information. |
| [Rcp_ResponseCookies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_cookies) * [cookies](#cookies) | Response cookies. |
| const [Rcp_ResponseCallbackObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_callback_object) * [responseCallback](#responsecallback) | Response callback. |
| void(* [destroyResponse](#destroyresponse) )(struct [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response) *response) | Method used to destroy a response. |
| void * [responsePrivate](#responseprivate) | Extended fields. |

#### Struct Member Variable Description

#### body

```
Rcp_Buffer Rcp_Response::body
```

**Description**

Response body.

#### cookies

```
Rcp_ResponseCookies* Rcp_Response::cookies
```

**Description**

Response cookies.

#### debugInfo

```
Rcp_DebugInfo* Rcp_Response::debugInfo
```

**Description**

Debugging information about request/response processing.

The collected events depend on [Rcp_TracingConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___tracing_configuration).

#### destroyResponse

```
void(* Rcp_Response::destroyResponse) (struct Rcp_Response *response)
```

**Description**

Method used to destroy a response.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| response | Response to be destroyed, which is a pointer to [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response). |

#### effectiveUrl

```
char* Rcp_Response::effectiveUrl
```

**Description**

Valid URL used last time.

If redirection is performed or [Rcp_SessionConfiguration.baseUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_configuration#baseurl) is set, the valid URL may be different from [Rcp_Request.url](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request#url).

#### headers

```
Rcp_Headers* Rcp_Response::headers
```

**Description**

Response header.

#### request

```
const Rcp_Request* Rcp_Response::request
```

**Description**

Request that triggers the creation of a response.

#### responseCallback

```
const Rcp_ResponseCallbackObject* Rcp_Response::responseCallback
```

**Description**

Response callback.

#### responsePrivate

```
void* Rcp_Response::responsePrivate
```

**Description**

Extended fields.

#### statusCode

```
Rcp_StatusCode Rcp_Response::statusCode
```

**Description**

Response status code.

#### timeInfo

```
Rcp_TimeInfo* Rcp_Response::timeInfo
```

**Description**

Response time information.

Whether to collect the information depends on the configuration in the [Rcp_TracingConfiguration.collectTimeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___tracing_configuration#collecttimeinfo) file.
