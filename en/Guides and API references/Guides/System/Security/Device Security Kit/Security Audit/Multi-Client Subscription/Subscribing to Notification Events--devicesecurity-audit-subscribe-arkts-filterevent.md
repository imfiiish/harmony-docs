---
title: "Subscribing to Notification Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-subscribe-arkts-filterevent
fileName: devicesecurity-audit-subscribe-arkts-filterevent
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Security Audit > Multi-Client Subscription"
updated: "2026-12-02 11:53:23"
---
# Subscribing to Notification Events

#### Use Cases

Starting from version 6.0.0(20), unified security audit data multi-client subscription and unsubscription APIs as well as filter adding and deletion APIs are provided for apps to obtain security audit data on a device based on filters, for auditing purposes. For details, see the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#notifyevent).

#### Constraints

1. Currently, this capability is supported only on PCs/2-in-1 devices.
2. A maximum of two client instances can be created for a process, and a maximum of 16 client instances can be created for a device.
3. A maximum of 256 filters can be set for a client instance, and each filter can have a maximum of 10 values.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/F0YmebNMTjCCWGOycUeQSg/en-us_image_0000002800269754.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE644972FB706203012917FC52EF566680C677C65242E0009DE4EC924CC5078C)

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

For details about the APIs and their usage, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#newclient).

| API | Description |
| --- | --- |
| newClient(callback: Callback<AuditEvent>): Client | Creates an audit notification event management object (client). The client provides the subscription, unsubscription, event filter adding, and event filter deletion functions. |
| deleteClient(client:Client): void | Deletes an audit notification event management object. |
| subscribe(events: NotifyEvent[]): void | Subscribe to audit notification events. |
| unsubscribe(events: NotifyEvent[]): void | Unsubscribes from audit notification events. |
| addFilter(event: NotifyEvent, filter: Filter): void | Adds a filter for an audit notification event. |
| removeFilter(event: NotifyEvent, filter: Filter): void | Deletes a filter of an audit notification event. |

#### Development Procedure

- When preparing for the development, you need to apply for the **ohos.permission.QUERY_AUDIT_EVENT** permission.
- Only enterprise apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Permissions for Enterprise Applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps).

1. Import the Device Security Kit module and related public modules.
  ```
  import { securityAudit } from '@kit.DeviceSecurityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Create a client instance for audit notification event management.
  ```
  let client: securityAudit.Client | undefined = undefined;
  const TAG = 'SecurityAuditJsTest';
  const callback = (event: securityAudit.AuditEvent): void => {
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func eventId= ' + event.eventId);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func version= ' + event.version);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func content= ' + event.content);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func timestamp= ' + event.timestamp);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func userId= ' + event.userId);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func deviceId= ' + event.deviceId);
  };
  try {
    client = securityAudit.newClient(callback);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'newClient failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
3. Subscribe to audit notification events.
  ```
  try {
    hilog.info(0x0000, TAG, 'subscribe begin.');
    client?.subscribe([0x02D000000]);
    hilog.info(0x0000, TAG, 'Succeeded in subscribe.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'subscribe failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
4. Add a filter for the audit notification event.
  ```
  let filter : securityAudit.Filter = {
    type: 0x00000200,
    isInclude: true,
    values : ['2']
  };
  try {
    hilog.info(0x0000, TAG, 'addFilter begin.');
    client?.addFilter(0x02D000000, filter);
    hilog.info(0x0000, TAG, 'Succeeded in addFilter.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'addFilter failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
5. Unsubscribe from the audit notification event.
  ```
  try {
    hilog.info(0x0000, TAG, 'unsubscribe begin.');
    client?.unsubscribe([0x02D000000]);
    hilog.info(0x0000, TAG, 'Succeeded in unsubscribe.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'unsubscribe failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
6. Delete the filter of the audit notification event.
  ```
  try {
    hilog.info(0x0000, TAG, 'removeFilter begin.');
    client?.removeFilter(0x02D000000, filter);
    hilog.info(0x0000, TAG, 'Succeeded in removeFilter.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'removeFilter failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
7. Delete the client instance for audit notification event management.
  ```
  try {
    securityAudit.deleteClient(client);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'deleteClient failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
