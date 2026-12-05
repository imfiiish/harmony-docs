---
title: "Canceling a Network Request (C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-netcancle-c
fileName: remote-communication-netcancle-c
lang: en
section: "Guides and API references > Guides > System > Network > Remote Communication Kit > Network Communication Using HTTP > Initiating an HTTP Request and Obtaining a Response"
updated: "2026-12-02 11:53:29"
---
# Canceling a Network Request (C++)

In the framework of Remote Communication Kit, you can use the **HMS_Rcp_CancelSession** method to cancel all ongoing network requests associated with a specified session. If you need to cancel a specific network request instead, use the **HMS_Rcp_CancelRequest** method and pass the request to be canceled. This feature offers granular control over the execution of network requests for you. To sum up, you can flexibly use the **HMS_Rcp_CancelRequest** method to both optimize use of network resources and improve user experience of your app.

#### Constraints

The network request cancellation capability supports phones, 2-in-1 devices, tablets, and wearables. Starting from version 5.1.1(19), it is also supported on TVs.

#### API Description

For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#hms_rcp_cancelrequest).

| API | Description |
| --- | --- |
| uint32_t HMS_Rcp_CancelRequest([Rcp_Session](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_session) *session, const [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_request) *request); | Cancels a specified request or all ongoing requests in a session. |

#### Example

1. Import required modules on CPP.
  ```
  #include "RemoteCommunicationKit/rcp.h"
  #include <cstdlib>
  #include <cstring>
  #include <cstdio>
  #include <thread>
  ```
2. Add the following library to **CMakeLists.txt**. (For details, please refer to [Preparations for C API Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-preparations#preparations-for-c-api-development).)
  ```
  librcp_c.so
  ```
3. Create a session, initiate a FETCH request, and call **HMS_Rcp_CancelRequest** to cancel the request. Destroy the request and close the session. Replace https://www.example.com with the actual URL to request.
  ```
  const char *kHttpServerAddress = "http://www.example.com/delete";
  Rcp_Request *request = HMS_Rcp_CreateRequest(kHttpServerAddress);
  request->method = RCP_METHOD_DELETE;
  uint32_t errCode = 0;
  // Create a session.
  Rcp_Session *session = HMS_Rcp_CreateSession(NULL, &errCode);
  // Configure the request callback.
  Rcp_ResponseCallbackObject responseCallback = {ResponseCallback, NULL};
  // Initiate a FETCH request.
  errCode = HMS_Rcp_Fetch(session, request, &responseCallback);
  // Cancel the request and process errCode.
  errCode = HMS_Rcp_CancelRequest(session, request);
  napi_value value = nullptr;
  napi_create_int32(env, errCode, &value);
  napi_resolve_deferred(env, ctx->deferred, value);
  // Cancel ongoing requests before closing the session.
  errCode = HMS_Rcp_CancelSession(session);
  // Destroy the request.
  HMS_Rcp_DestroyRequest(request);
  // Close the session.
  errCode = HMS_Rcp_CloseSession(&session);
  ```
