---
title: "Querying Notification Client Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-acquireallclientsinfo-arkts
fileName: devicesecurity-audit-acquireallclientsinfo-arkts
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Security Audit"
updated: "2026-12-02 11:53:17"
---
# Querying Notification Client Information

Since 26.0.0, your app can obtain information about all security audit notification clients on the device.

#### Use Cases

Your app can call the [acquireAllClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquireallclientsinfo) API to obtain information about all security audit notification clients that have subscribed to notification events on a device, including the number of created clients and the process name, process ID, and user ID of the creator of each client.

#### Constraints

1. Currently, this capability is supported only on PCs/2-in-1 devices.
2. Currently, information about all security audit notification clients can be queried. A maximum of 16 clients are supported.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/z590xB72QOa-s-fBq7b-Pg/en-us_image_0000002800269756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5B80B71C44A9C2EDE8120412A45985806D5FFE17C0D20C10DBB5FA42DD41F9F)

**Process description:**

1. Your app calls the acquireAllClientsInfo API to obtain information about all notification clients.
2. The acquireAllClientsInfo API synchronously returns the notification client information to your app, which then processes services based on the returned information.

#### API Description

The following table lists the APIs. For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquireallclientsinfo).

| API | Description |
| --- | --- |
| [acquireAllClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquireallclientsinfo)(): string | Obtains information about all security audit notification clients. |

#### Development Procedure

When preparing for the development, you need to apply for the **ohos.permission.QUERY_AUDIT_EVENT** permission. Only enterprise apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Permissions for Enterprise Applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps).

1. Import the Device Security Kit module and related public modules.
  ```
  import { securityAudit } from '@kit.DeviceSecurityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [acquireAllClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquireallclientsinfo) API to obtain information about all notification clients.
  ```
  const TAG = 'SecurityAuditJsTest';
  try {
    hilog.info(0x0000, TAG, 'acquireAllClientsInfo begin.');
    const result = securityAudit.acquireAllClientsInfo();
    hilog.info(0x0000, TAG, 'Succeeded in acquireAllClientsInfo.');
    // ...
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'acquireAllClientsInfo failed: %{public}d %{public}s', e.code, e.message);
    // ...
  }
  ```
