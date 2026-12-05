---
title: "Subscribing to Authentication Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-subscribe-c-auth
fileName: devicesecurity-audit-subscribe-c-auth
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Security Audit > Multi-Client Subscription (C/C++)"
updated: "2026-12-02 11:53:26"
---
# Subscribing to Authentication Events

#### Use Cases

Starting from version 6.0.0(20), unified security audit data multi-client subscription and unsubscription, filter adding and deletion, and authentication APIs are provided for apps to obtain security audit data on a device and perform subscription, filtering, and authentication as needed for auditing purposes.

| Audit Event ID | Description |
| --- | --- |
| 0x1C801100 | File creation authentication event. |
| 0x1C801101 | File opening authentication event. |
| 0x1C801102 | File renaming authentication event. |
| 0x1C801103 | File deletion authentication event. |
| 0x1C801104 | Authentication event for extended file attribute setting. |
| 0x1C801105 | Authentication event for extended file attribute deletion. |
| 0x1C801106 | File read completion authentication event. **Since:** 26.0.0 |
| 0x1C801400 | Process execution authentication event. **Since:** 26.0.0 |

#### Constraints

1. Currently, this capability is supported only on PCs/2-in-1 devices.
2. A maximum of two client instances can be created for a process, and a maximum of 16 client instances can be created for a device.
3. A maximum of 256 positive filter values and 256 negative filter values can be set for a client instance. Events meeting the positive filter values are not returned to the subscriber, and events meeting the negative filter values are returned to the subscriber.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/fhXyNKCpQTucKczeh37MYQ/en-us_image_0000002800109818.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=5886A069BD1CB5E763F7050F04C8E261F432F260C6271539162B8339E6BD4BFE)

**Process description:**

1. Create a client instance for subscribing to audit authentication events (hereinafter referred to as events) and provide a callback.
2. Use the instance created in step 1 to subscribe to events by providing event IDs.
3. Use the instance created in step 1 to set event filters by providing event IDs and filter information.
4. When an event occurs, the audit service filters the event based on the specified filter. If the event meets the filter, the callback is triggered to notify the client that has subscribed to the event.
5. Formulate an authentication policy based on audit data.
6. Use the instance created in step 1 to set the authentication policy for the received event.
7. When the service ends, use the instance created in step 1 to delete filters and unsubscribe from the events.
8. Delete the instance created in step 1.
  You can also set filters before subscribing to events.
  After an instance is deleted, all subscriptions and filters of the instance are removed.

#### API Description

For details about the APIs and their usage, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_newauthclient).

| API | Description |
| --- | --- |
| int32_t HMS_SecurityAudit_NewAuthClient(SecurityAudit_AuthClient** client, SecurityAudit_Handler handler); | Creates an audit authentication event management object (AuthClient). The AuthClient provides the subscription, unsubscription, event filter adding, event filter deletion, and authentication functions. The default action is permit upon timeout. |
| int32_t HMS_SecurityAudit_NewAuthClientWithConfiguration(SecurityAudit_AuthClient** outOwnedClient, SecurityAudit_Handler handler, const SecurityAudit_AuthClientConfiguration* configuration); | Creates an authentication event management client. The default timeout action can be configured. **Since:** 26.0.0 |
| int32_t HMS_SecurityAudit_DeleteAuthClient(SecurityAudit_AuthClient* client); | Deletes an audit authentication event management object. |
| int32_t HMS_SecurityAudit_SubscribeAuthEvent(const SecurityAudit_AuthClient* client, const SecurityAudit_Auth_Event *events, uint64_t count); | Subscribe to an audit authentication event. |
| int32_t HMS_SecurityAudit_UnsubscribeAuthEvent(const SecurityAudit_AuthClient* client, const SecurityAudit_Auth_Event *events, uint64_t count); | Unsubscribes from audit authentication events. |
| int32_t HMS_SecurityAudit_AddAuthEventFilter(const SecurityAudit_AuthClient* client, SecurityAudit_Auth_Event event, const SecurityAudit_Filter *filter); | Adds a filter for an audit authentication event. |
| int32_t HMS_SecurityAudit_RemoveAuthEventFilter(const SecurityAudit_AuthClient* client, SecurityAudit_Auth_Event event, const SecurityAudit_Filter *filter); | Deletes a filter of an audit authentication event. |
| int32_t HMS_SecurityAudit_Auth(const SecurityAudit_AuthClient* client, const SecurityAudit_Event *event, SecurityAudit_AuthResult authResult); | Sets the authentication result for an audit authentication event. |
| int32_t HMS_SecurityAudit_CreateAuthClientConfiguration(SecurityAudit_AuthClientConfiguration** outOwnedConfiguration); | Creates a configuration object for an authentication event management client. **Since:** 26.0.0 |
| int32_t HMS_SecurityAudit_DestroyAuthClientConfiguration(SecurityAudit_AuthClientConfiguration* configuration); | Destroys a configuration object for an authentication event management client. **Since:** 26.0.0 |
| int32_t HMS_SecurityAudit_AuthClientConfiguration_SetTimeoutAuthResult(SecurityAudit_AuthClientConfiguration* configuration, SecurityAudit_AuthResult authResult); | Sets the default authorization result upon timeout. **Since:** 26.0.0 |

#### Development Procedure

- When preparing for the development, you need to apply for the **ohos.permission.kernel.AUTH_AUDIT_EVENT** permission.
- Only enterprise apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Permissions for Enterprise Applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps).

1. Import and link the security audit shared library in **CMakeLists.txt**.
  ```
  find_library(dsm-lib libsecurityaudit_ndk.z.so)
  target_link_libraries(entry PUBLIC libace_napi.z.so ${dsm-lib})
  ```
2. Import the security audit header file.
  ```
  #include <cstdio>
  #include "DeviceSecurityKit/security_audit.h"
  ```
3. Globally define an authentication event management client and a callback function containing the authentication policy.
  ```
  SecurityAudit_AuthClient *client = nullptr;
  void AuthAllowCb(const SecurityAudit_Event *events, uint64_t count)
  {
      if (events == nullptr) {
          printf("events nullptr");
          return;
      }
      if (client == nullptr) {
          printf("client nullptr");
          return;
      }
      for (uint64_t i = 0; i < count; i++) {
          printf("event metadata = %s \n", events[i].metadata);
          printf("event content = %s \n", events[i].content);
          printf("event id = %ld \n", events[i].eventId);
          const SecurityAudit_Event *singleEvent = &events[i];
          HMS_SecurityAudit_Auth(client, singleEvent, SECURITY_AUDIT_AUTH_RESULT_DENY);
      }
  }
  ```
4. (Optional) Create and configure a configuration object for an authentication event client to set the default authentication policy upon timeout. (This function is supported in API version 26.0.0 and later.)
  If this parameter is not set, the default policy is permit upon timeout. When [HMS_SecurityAudit_NewAuthClientWithConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_newauthclientwithconfiguration) is used to create a client, this configuration object must be used together.
  ```
  SecurityAudit_AuthClientConfiguration *configuration = nullptr;
  int32_t retConfig = HMS_SecurityAudit_CreateAuthClientConfiguration(&configuration);
  if (retConfig != 0 || configuration == nullptr) {
      printf("create configuration fail");
      return nullptr;
  }
  //Set the default authentication result upon timeout to deny.
  retConfig = HMS_SecurityAudit_AuthClientConfiguration_SetTimeoutAuthResult(configuration,
      SECURITY_AUDIT_AUTH_RESULT_DENY);
  if (retConfig != 0) {
      printf("set timeout auth result fail");
      HMS_SecurityAudit_DestroyAuthClientConfiguration(configuration);
      return nullptr;
  }
  ```
5. Create a client instance for audit authentication event management.
  If a configuration object has been created, use the [HMS_SecurityAudit_NewAuthClientWithConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_newauthclientwithconfiguration) API to create a client.
  ```
  SecurityAudit_Handler handler = AuthAllowCb;
  client = nullptr;
  HMS_SecurityAudit_NewAuthClientWithConfiguration(&client, handler, configuration);
  if (client == nullptr) {
      printf("client is null");
      HMS_SecurityAudit_DestroyAuthClientConfiguration(configuration);
      return;
  }
  ```
  If you do not need to customize the default authentication policy for timeout, you can use the [HMS_SecurityAudit_NewAuthClient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_newauthclient) API to create a client (default timeout policy: permit).
  ```
  SecurityAudit_Handler handler = AuthAllowCb;
  HMS_SecurityAudit_NewAuthClient(&client, handler);
  if (client == nullptr) {
      printf("client is null");
      return;
  }
  ```
  After the configuration object is passed to [HMS_SecurityAudit_NewAuthClientWithConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_newauthclientwithconfiguration), the client takes over the ownership of the object. You do not need to call [HMS_SecurityAudit_DestroyAuthClientConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_destroyauthclientconfiguration) to destroy the configuration object.
6. Subscribe to an audit authentication event.
  ```
  SecurityAudit_Auth_Event event[1] = {SECURITY_AUDIT_AUTH_EVENT_FILE_CREATE};
  int32_t ret = HMS_SecurityAudit_SubscribeAuthEvent(client, event, 1);
  if (ret != 0) {
      // ...
      printf("subscribe fail");
      return;
  }
  ```
7. Add a filter for the audit authentication event.
  ```
  SecurityAudit_Filter filter = {};
  filter.type = PROCESS_NAME_PREFIX;
  const char* filterStr[1] = {"1"};
  filter.value = filterStr;
  filter.valueCount = 1;
      
  ret = HMS_SecurityAudit_AddAuthEventFilter(client, SECURITY_AUDIT_AUTH_EVENT_FILE_CREATE, &filter);
  if (ret != 0) {
      // ...
      printf("addfilter fail");
      return;
  }
  ```
8. Unsubscribe from the audit authentication event.
  ```
  ret = HMS_SecurityAudit_UnsubscribeAuthEvent(client, event, 1);
  if (ret != 0) {
      // ...
      printf("unsubscribe fail");
      return;
  }
  ```
9. Delete the filter of the audit authentication event.
  ```
  ret = HMS_SecurityAudit_RemoveAuthEventFilter(client, SECURITY_AUDIT_AUTH_EVENT_FILE_CREATE, &filter);
  if (ret != 0) {
      // ...
      printf("removefilter fail");
      return;
  }
  ```
10. Delete the client instance for audit authentication event management.

```
ret = HMS_SecurityAudit_DeleteAuthClient(client);
if (ret != 0) {
    printf("deleteclient fail");
}
```
