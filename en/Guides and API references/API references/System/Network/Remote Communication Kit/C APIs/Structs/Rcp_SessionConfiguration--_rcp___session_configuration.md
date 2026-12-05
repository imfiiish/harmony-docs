---
title: "Rcp_SessionConfiguration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_configuration
fileName: _rcp___session_configuration
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_SessionConfiguration

#### Overview

Session configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_SessionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_sessiontype) [type](#type) | Session type. |
| [Rcp_InterceptorArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor_array) [interceptors](#interceptors) | Custom asynchronous interceptor array. |
| [Rcp_SyncInterceptorArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___sync_interceptor_array) [syncInterceptors](#syncinterceptors) | Custom synchronous interceptor array. |
| const char * [baseUrl](#baseurl) | Base URL. |
| [Rcp_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_headers) * [headers](#headers) | Request header. |
| [Rcp_RequestCookies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_requestcookies) * [cookies](#cookies) | Request cookies. |
| [Rcp_SessionListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_listener) [sessionListener](#sessionlistener) | Callback function for listening for **close()** and **cancel()** events of sessions. |
| [Rcp_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___configuration) * [requestConfiguration](#requestconfiguration) | Default request configuration. These options can be overridden by [Request.configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request#configuration). |
| [Rcp_ConnectionConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___connection_configuration) [connectionConfiguration](#connectionconfiguration) | Connection configuration. |

#### Struct Member Variable Description

#### baseUrl

```
const char* Rcp_SessionConfiguration::baseUrl
```

**Description**

Base URL.

For example, if the requested URL is **?name=value** and the base URL is https://example.com, the final URL would be https://example.com?name=value.

#### connectionConfiguration

```
Rcp_ConnectionConfiguration Rcp_SessionConfiguration::connectionConfiguration
```

**Description**

Connection configuration.

This variable specifies the maximum number of concurrent connections allowed in the session and the maximum number of concurrent connections to a single host.

#### cookies

```
Rcp_RequestCookies* Rcp_SessionConfiguration::cookies
```

**Description**

Request cookies.

If [HMS_Rcp_Fetch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#hms_rcp_fetch) or [HMS_Rcp_FetchSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#hms_rcp_fetchsync) is called and [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) of the parameter does not contain [Rcp_RequestCookies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_requestcookies), [Rcp_SessionConfiguration.cookies](#cookies) will be [Rcp_Request.cookies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request#cookies). If both of them exist, they will be combined.

#### headers

```
Rcp_Headers* Rcp_SessionConfiguration::headers
```

**Description**

Request header.

If [HMS_Rcp_Fetch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#hms_rcp_fetch) or [HMS_Rcp_FetchSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#hms_rcp_fetchsync) is called and [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) does not contain [Rcp_Headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_headers), [Rcp_SessionConfiguration.headers](#headers) will be [Rcp_Request.headers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request#headers). If both of them exist, they will be combined.

#### interceptors

```
Rcp_InterceptorArray Rcp_SessionConfiguration::interceptors
```

**Description**

Custom asynchronous interceptor array.

Asynchronous interceptors will be converted into an interceptor chain.

If the input is [A, B, C, D], the processing logic will be A -> B -> C -> D -> defaultHandler.

#### requestConfiguration

```
Rcp_Configuration* Rcp_SessionConfiguration::requestConfiguration
```

**Description**

Default request configuration. These options can be overridden by [Request.configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request#configuration).

#### sessionListener

```
Rcp_SessionListener Rcp_SessionConfiguration::sessionListener
```

**Description**

Callback function for listening for **close()** and **cancel()** events of sessions.

#### syncInterceptors

```
Rcp_SyncInterceptorArray Rcp_SessionConfiguration::syncInterceptors
```

**Description**

Custom synchronous interceptor array.

Synchronous interceptors will be converted into an interceptor chain.

If the input is [A, B, C, D], the processing logic will be A -> B -> C -> D -> defaultHandler.

#### type

```
Rcp_SessionType Rcp_SessionConfiguration::type
```

**Description**

Session type.
