---
title: "Subscribing to Notification Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-subscribe-c-filterevent
fileName: devicesecurity-audit-subscribe-c-filterevent
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Security Audit > Multi-Client Subscription (C/C++)"
updated: "2026-12-02 11:53:23"
---
# Subscribing to Notification Events

#### Use Cases

Starting from version 6.0.0(20), unified security audit data multi-client subscription and unsubscription APIs as well as filter adding and deletion APIs are provided for apps to obtain security audit data on a device based on filters, for auditing purposes. For details, see the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#securityaudit_notify_event).

#### Constraints

1. Currently, this capability is supported only on PCs/2-in-1 devices.
2. A maximum of two client instances can be created for a process, and a maximum of 16 client instances can be created for a device.
3. A maximum of 256 filters can be set for a client instance, and each filter can have a maximum of 10 values.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/5-PsU0KwQ0CR64omJ_Qt0w/en-us_image_0000002800269754.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9AB6888736B3625CBD5FF7D3D4A71477994459B992B916A9A5EA1CE651C5600)

**Process description:**

1. Create a client instance for subscribing to audit notification events (hereinafter referred to as events) and provide a callback.
2. Use the instance created in step 1 to subscribe to events by providing event IDs.
3. Use the instance created in step 1 to set event filters by providing event IDs and filter information.
4. When an event occurs, the audit service filters the event based on the specified filter. If the event meets the filter, the callback is triggered to notify the client that has subscribed to the event.
5. Process services based on the audit data.
6. If the audit data does not need to be filtered or used any more, use the instance created in step 1 to delete filters and unsubscribe from the events.
7. If the instance does not need to used any more, delete it.
  You can also set filters before subscribing to events.
  After an instance is deleted, all subscriptions and filters of the instance are removed.

#### API Description

The following table lists the APIs. For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_newclient).

| API | Description |
| --- | --- |
| int32_t HMS_SecurityAudit_NewClient(SecurityAudit_Client** client, SecurityAudit_Handler handler) | Creates a notification event management object (client). The client provides the subscription, unsubscription, event filter adding, and event filter deletion functions. |
| int32_t HMS_SecurityAudit_DeleteClient(SecurityAudit_Client* client) | Deletes an audit notification event management object. |
| int32_t HMS_SecurityAudit_Subscribe(const SecurityAudit_Client* client, const SecurityAudit_Notify_Event *events, uint64_t count) | Subscribe to audit notification events. |
| int32_t HMS_SecurityAudit_Unsubscribe(const SecurityAudit_Client* client, const SecurityAudit_Notify_Event *events, uint64_t count) | Unsubscribes from audit notification events. |
| int32_t HMS_SecurityAudit_AddFilter(const SecurityAudit_Client* client, SecurityAudit_Notify_Event event, const SecurityAudit_Filter *filter) | Adds a filter for an audit notification event. |
| int32_t HMS_SecurityAudit_RemoveFilter(const SecurityAudit_Client* client, SecurityAudit_Notify_Event event, const SecurityAudit_Filter *filter) | Deletes a filter of an audit notification event. |

#### Development Procedure

- When preparing for the development, you need to apply for the **ohos.permission.QUERY_AUDIT_EVENT** permission.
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
3. Define the callback function for notification events globally.
  ```
  void Notify(const SecurityAudit_Event *events, uint64_t count)
  {
      if (events == nullptr) {
          printf("events nullptr");
          return;
      }
      for (uint64_t i = 0; i < count; i++) {
          printf("event content = %s", events[i].content);
          printf("event id = %ld", events[i].eventId);
      }
  }
  ```
4. Create a client instance for audit notification event management.
  ```
  SecurityAudit_Client *notifyClient = NULL;
  // ...
      SecurityAudit_Handler handler = Notify;
      HMS_SecurityAudit_NewClient(&notifyClient, handler);
      if (notifyClient == nullptr) {
          printf("client is null");
          return 0;
      }
  ```
5. Subscribe to audit notification events.
  ```
  SecurityAudit_Notify_Event event[1] = {SECURITY_AUDIT_NOTIFY_EVENT_KIA_READ};
  int32_t ret = HMS_SecurityAudit_Subscribe(notifyClient, event, 1);
  if (ret != 0) {
      // ...
      printf("subscribe fail");
      return;
  }
  ```
6. Add a filter for the audit notification event.
  ```
  SecurityAudit_Filter filter = {};
  filter.type = PROCESS_NAME_PREFIX;
  const char* filterStr[1] = {"1"};
  filter.value = filterStr;
  filter.valueCount = 1;
  ret = HMS_SecurityAudit_AddFilter(notifyClient, SECURITY_AUDIT_NOTIFY_EVENT_KIA_READ, &filter);
  if (ret != 0) {
      // ...
      printf("addfilter fail");
      return;
  }
  ```
7. Unsubscribe from the audit notification event.
  ```
  ret = HMS_SecurityAudit_Unsubscribe(notifyClient, event, 1);
  if (ret != 0) {
      // ...
      printf("unsubscribe fail");
      return;
  }
  ```
8. Delete the filter of the audit notification event.
  ```
  ret = HMS_SecurityAudit_RemoveFilter(notifyClient, SECURITY_AUDIT_NOTIFY_EVENT_KIA_READ, &filter);
  if (ret != 0) {
      // ...
      printf("removefilter fail");
      return;
  }
  ```
9. Delete the client instance for audit notification event management.
  ```
  ret = HMS_SecurityAudit_DeleteClient(notifyClient);
  if (ret != 0) {
      printf("deleteclient fail");
  }
  ```
