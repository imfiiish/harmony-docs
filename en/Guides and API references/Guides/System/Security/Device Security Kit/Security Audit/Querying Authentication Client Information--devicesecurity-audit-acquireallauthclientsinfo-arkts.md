---
title: "Querying Authentication Client Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-acquireallauthclientsinfo-arkts
fileName: devicesecurity-audit-acquireallauthclientsinfo-arkts
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Security Audit"
updated: "2026-12-02 11:53:18"
---
# Querying Authentication Client Information

Since API version 26.0.0, the function of querying authentication client information is added. This function allows app to obtain information about all clients that have subscribed to authentication events on the device. Authentication information refers to the records of security audit events that are intercepted and blocked by the system.

#### Use Cases

An app can call the [acquireAllAuthClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquireallauthclientsinfo) API to obtain information about all clients that have subscribed to authentication events on a device, including the number of created clients and the process name, process ID, and user ID of the creator of each client. This API is usually used to obtain information about clients that have been created on a device when an app fails to create an authentication client.

#### Constraints

1. Currently, this capability is supported only on PCs/2-in-1 devices.
2. Currently, information about all security audit authentication clients can be queried. A maximum of 16 clients are supported.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/kcdC-KKvR1-tlkiNNLd4Ug/en-us_image_0000002800109820.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=5491EC130A10B665951309AC84D2D4754E08D0F3A66B693B44D16689FB8D661B)

**Process description:**

1. An app calls the acquireAllAuthClientsInfo API to obtain information about all authentication clients.
2. The acquireAllAuthClientsInfo API synchronously returns the authentication client information to the app, which then processes services based on the returned information.

#### API Description

The following table lists the APIs. For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquireallauthclientsinfo).

| API | Description |
| --- | --- |
| [acquireAllAuthClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquireallauthclientsinfo)(): string | Obtains information about all security audit authentication clients. |

#### Development Procedure

When preparing for the development, you need to apply for the **ohos.permission.kernel.AUTH_AUDIT_EVENT** permission. Only enterprise apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Permissions for Enterprise Applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps).

1. Import the Device Security Kit module and related public modules.
  ```
  import { securityAudit } from '@kit.DeviceSecurityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [acquireAllAuthClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquireallauthclientsinfo) API to obtain information about all authentication clients.
  ```
  const TAG = 'SecurityAuditJsTest';
  try {
    hilog.info(0x0000, TAG, 'acquireAllAuthClientsInfo begin.');
    const result = securityAudit.acquireAllAuthClientsInfo();
    hilog.info(0x0000, TAG, 'Succeeded in acquireAllAuthClientsInfo.');
    // ...
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'acquireAllAuthClientsInfo failed: %{public}d %{public}s', e.code, e.message);
    // ...
  }
  ```
