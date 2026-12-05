---
title: "Closing a Session (C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-netclose-c
fileName: remote-communication-netclose-c
lang: en
section: "Guides and API references > Guides > System > Network > Remote Communication Kit > Network Communication Using HTTP > Initiating an HTTP Request and Obtaining a Response"
updated: "2026-12-02 11:53:30"
---
# Closing a Session (C++)

When a remote communication request is completed (data has been successfully sent and acknowledged) or the communication attempt has failed due to timeout or other errors, you need to call relevant methods to close the session or release resources. This is primarily to:

- Free up resources, such as memory, network bandwidth, and processor time, allocated during communication for data transmission and reception. Once communication is complete, these resources should be promptly released for other tasks or communications.
- Clear all involved internal states when a session is closed, including caches and connection flags. By doing this, you can avoid potential issues such as resource leaks and state conflicts, ensuring system stability.
- Improve performance by releasing resources promptly. For example, quick release of network bandwidth resources can reduce latency and enhance the efficiency of future communications.
- Recover from communication errors more quickly to prevent resource locks or deadlocks.

Promptly closing sessions and releasing associated resources upon request completion is crucial for maintaining system health and efficiency. This not only optimizes resource utilization but also enhances system stability and reliability.

#### Constraints

The session closing capability supports phones, 2-in-1 devices, tablets, and wearables. Starting from version 5.1.1(19), it is also supported on TVs.

#### API Description

For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#hms_rcp_closesession).

| API | Description |
| --- | --- |
| uint32_t HMS_Rcp_CloseSession([Rcp_Session](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_session) **session); | Closes a session. |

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
3. Create a session, initiate a request, and close the session. Replace https://www.example.com with the actual URL to request. After the response is returned, destroy the request and close the session.
  ```
  const char *kHttpServerAddress = "http://www.example.com";
  Rcp_Request *request = HMS_Rcp_CreateRequest(kHttpServerAddress);
  request->method = RCP_METHOD_GET;
  uint32_t errCode = 0;
  // Create a session.
  Rcp_Session *session = HMS_Rcp_CreateSession(NULL, &errCode);
  // Configure the request callback.
  Rcp_ResponseCallbackObject responseCallback = {ResponseCallback, NULL};
  // Initiate a FETCH request.
  errCode = HMS_Rcp_Fetch(session, request, &responseCallback);
  // Cancel ongoing requests before closing the session.
  errCode = HMS_Rcp_CancelSession(session);
  // Close the session.
  errCode = HMS_Rcp_CloseSession(&session);
  napi_value value = nullptr;
  napi_create_int32(env, errCode, &value);
  napi_resolve_deferred(env, ctx->deferred, value);
  // Destroy the request.
  HMS_Rcp_DestroyRequest(request);
  ```
