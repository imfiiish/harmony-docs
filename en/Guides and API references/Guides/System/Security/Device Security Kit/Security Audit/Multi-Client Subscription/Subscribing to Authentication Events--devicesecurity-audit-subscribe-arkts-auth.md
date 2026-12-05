---
title: "Subscribing to Authentication Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-subscribe-arkts-auth
fileName: devicesecurity-audit-subscribe-arkts-auth
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Security Audit > Multi-Client Subscription"
updated: "2026-12-02 11:53:25"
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/hvcHsJlBTHmAGOHgdJDuVQ/en-us_image_0000002800109818.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=95EB232D41691F497629997355C9E5C2BA7857A855A0C3BB548865F15B074AA0)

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

For details about the APIs and their usage, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#newauthclient).

| API | Description |
| --- | --- |
| newAuthClient(callback: Callback<AuditEvent>): AuthClient; | Creates an audit authentication event management object (AuthClient). The AuthClient provides the subscription, unsubscription, event filter adding, event filter deletion, and authentication functions (default timeout policy: permit). |
| newAuthClient(callback: Callback<AuditEvent>, configuration: AuthClientConfiguration): AuthClient; | Creates an audit authentication event management object (AuthClient) (the default timeout action can be set to block). The AuthClient provides the subscription, unsubscription, event filter adding, event filter deletion, and authentication functions. |
| deleteAuthClient(client: AuthClient): void; | Deletes an audit authentication event management object. |
| interface AuthClient { subscribe(events: AuthEvent[]): void; } | Subscribe to an audit authentication event. |
| interface AuthClient { unsubscribe(events: AuthEvent[]): void; } | Unsubscribes from audit authentication events. |
| interface AuthClient { addFilter(event: AuthEvent, filter: Filter): void; } | Adds a filter for an audit authentication event. |
| interface AuthClient { removeFilter(event: AuthEvent, filter: Filter): void; } | Deletes a filter of an audit authentication event. |
| interface AuthClient { auth(auditEvent: AuditEvent, authResult: AuthResult): void; } | Sets the authentication result for an audit authentication event. |

#### Development Procedure

- When preparing for the development, you need to apply for the **ohos.permission.kernel.AUTH_AUDIT_EVENT** permission.
- Only enterprise apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Permissions for Enterprise Applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps).

1. Import the Device Security Kit module and related public modules.
  ```
  import { securityAudit } from '@kit.DeviceSecurityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Define the callback function that carries the authentication policy.
  ```
  const TAG = 'SecurityAuditAuthJsTest';
  let authClient: securityAudit.AuthClient | undefined = undefined;
  const allowEventCallback = (event: securityAudit.AuditEvent):void => {
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_Auth_JsApi_Func eventId= ' + event.eventId);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_Auth_JsApi_Func content= ' + event.content);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_Auth_JsApi_Func metadata= ' + event.metadata);
    try {
      authClient?.auth(event, securityAudit.AuthResult.ALLOW);
    } catch (error) {
      let e: BusinessError = error as BusinessError;
      hilog.error(0x0000, TAG, 'allowEventCallback', 'auth error:' + e.code);
    }
  };
  ```
3. Use the callback function containing the authentication policy to create a client instance for audit authentication event management.
  ```
  try {
    authClient = securityAudit.newAuthClient(allowEventCallback);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'newAuthClient failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
4. (Optional) Configure a client instance for the audit authentication event of the timeout default authentication policy by creating a configuration item.
  ```
  //Configure authentication after timeout.
  let config: securityAudit.AuthClientConfiguration = {
    timeoutAuthResult: securityAudit.AuthResult.DENY
  };
  try {
    authClient = securityAudit.newAuthClient(allowEventCallback, config);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'newAuthClient failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
  This is another method of creating a client. You can perform either this method or step 2. You can specify the default authorization result after the event response times out. If you do not specify the default authorization result, the event is permitted by default upon timeout. **Since:** 26.0.0
5. Subscribe to an audit authentication event.
  ```
  try {
    hilog.info(0x0000, TAG, 'subscribe begin.');
    authClient?.subscribe([securityAudit.AuthEvent.FILE_CREATE]);
    hilog.info(0x0000, TAG, 'Succeeded in subscribe.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'subscribe failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
6. Add a filter for the audit authentication event.
  ```
  let filter : securityAudit.Filter = {
    type: securityAudit.FilterType.PROCESS_PID_EQUAL,
    isInclude: true,
    values : ['2']
  };
  try {
    hilog.info(0x0000, TAG, 'addFilter begin.');
    authClient?.addFilter(securityAudit.AuthEvent.FILE_CREATE, filter);
    hilog.info(0x0000, TAG, 'Succeeded in addFilter.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'addFilter failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
7. Unsubscribe from the audit authentication event.
  ```
  try {
    hilog.info(0x0000, TAG, 'unsubscribe begin.');
    authClient?.unsubscribe([securityAudit.AuthEvent.FILE_CREATE]);
    hilog.info(0x0000, TAG, 'Succeeded in unsubscribe.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'unsubscribe failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
8. Delete the filter of the audit authentication event.
  ```
  try {
    hilog.info(0x0000, TAG, 'removeFilter begin.');
    authClient?.removeFilter(securityAudit.AuthEvent.FILE_CREATE, filter);
    hilog.info(0x0000, TAG, 'Succeeded in removeFilter.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'removeFilter failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
9. Delete the client instance for audit authentication event management.
  ```
  try {
    securityAudit.deleteAuthClient(authClient);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'deleteAuthClient failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
