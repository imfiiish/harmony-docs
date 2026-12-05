---
title: "Single-Client Subscription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-subscribe-arkts-suevent
fileName: devicesecurity-audit-subscribe-arkts-suevent
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Security Audit"
updated: "2026-12-02 11:52:56"
---
# Single-Client Subscription

#### Use Cases

Since version 5.0.0(12), unified security audit data single-client subscription and unsubscription APIs are provided for apps to obtain security audit data on a device, for auditing purposes. For details, see the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#notifyevent).

#### Constraints

Currently, this capability is supported only on PCs/2-in-1 devices.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/CZtt2_iBSRe3-D6hEnc_wQ/en-us_image_0000002828669639.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D2302E90FFB104E1F549F97A2C2EB156E2C9E6D31AA05D1095CD8014949C46F)

**Process description:**

1. An app subscribes to security audit data.
2. Device Security Kit calls the callback function to notify the app.
3. The app processes services based on the audit data.
4. The app unsubscribes from security audit data based on service needs.

#### API Description

The following table lists the security audit data subscription and unsubscription APIs. For details, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#onauditeventoccur).

| API | Description |
| --- | --- |
| on(type: 'auditEventOccur', auditEventInfo: AuditEventInfo, callback: Callback<AuditEvent>): void | Subscribes to security audit data. |
| off(type: 'auditEventOccur', auditEventInfo: AuditEventInfo, callback?: Callback<AuditEvent>): void | Unsubscribes from security audit data. |

#### Development Procedure

- When preparing for the development, you need to apply for the **ohos.permission.QUERY_AUDIT_EVENT** permission.
- Only enterprise apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Permissions for Enterprise Applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps).

1. Import the Device Security Kit module and related public modules.
  ```
  import { securityAudit } from '@kit.DeviceSecurityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Subscribe to a security audit event.
  ```
  const TAG: string = 'SecurityAuditJsTest';
  const callback = (event: securityAudit.AuditEvent): void => {
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func eventId= ' + event.eventId);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func version= ' + event.version);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func content= ' + event.content);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func timestamp= ' + event.timestamp);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func userId= ' + event.userId);
    hilog.info(0x0000, TAG, '%{public}s', 'Security_SecurityAudit_JsApi_Func deviceId= ' + event.deviceId);
  };
  let auditEventInfo: securityAudit.AuditEventInfo = {
    eventId: 0x810800800
  };
  
  try {
    hilog.info(0x0000, TAG, 'on begin.');
    securityAudit.on('auditEventOccur', auditEventInfo, callback);
    hilog.info(0x0000, TAG, 'Succeeded in on.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'on failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
3. Unsubscribe from the security audit event.
  ```
  try {
    hilog.info(0x0000, TAG, 'off begin.');
    securityAudit.off('auditEventOccur', auditEventInfo, callback);
    hilog.info(0x0000, TAG, 'Succeeded in off.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'off failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
