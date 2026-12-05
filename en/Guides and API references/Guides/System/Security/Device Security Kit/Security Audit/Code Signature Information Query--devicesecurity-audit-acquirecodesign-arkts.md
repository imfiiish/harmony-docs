---
title: "Code Signature Information Query"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-acquirecodesign-arkts
fileName: devicesecurity-audit-acquirecodesign-arkts
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Security Audit"
updated: "2026-12-02 11:53:15"
---
# Code Signature Information Query

Starting from 6.1.1(24), the file code signature information query API is supported, allowing you to obtain the signature information of signed files on a device.

#### Use Cases

The signature information includes the app ID, issuing organization certificate chain, signature digest, signature timestamp, and the hash algorithm used for the signing. Through the [acquireCodeSign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquirecodesign) API, your app can obtain code signature information to help assess the integrity and security of the code being executed. This helps prevent the execution of malicious software and enhances the device's security capabilities.

#### Constraints

1. Currently, this capability is supported only on PCs/2-in-1 devices.
2. Apps that call the acquireCodeSign API must have permission to read the target code signature file.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/VbikQUx1S6-yytXS1oHrJw/en-us_image_0000002828669641.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=D125729C792FB481EDDDB710265A0C5D13087B155F5607584B5FCA334CF212CA)

**Process description:**

1. An app calls the [acquireCodeSign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquirecodesign) API to query code signature information of a file.
2. The [acquireCodeSign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquirecodesign) API synchronously returns the code signature information of the file to the app.

#### API Description

The following table lists the APIs. For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquirecodesign).

| API | Description |
| --- | --- |
| [acquireCodeSign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquirecodesign)(path: string): string | Obtains the code signature information of the file specified by the input file path. |

#### Development Procedure

When preparing for the development, you need to apply for the ohos.permission.QUERY_AUDIT_EVENT permission. Only enterprise apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Permissions for Enterprise Applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps).

1. Import the Device Security Kit module and related public modules.
  ```
  import { securityAudit } from '@kit.DeviceSecurityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [acquireCodeSign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#acquirecodesign) API to obtain the code signature information of the input file.
  ```
  const TAG = 'SecurityAuditJsTest';
  let path = 'test';
  try {
    hilog.info(0x0000, TAG, 'acquireCodeSign begin.');
    const result = securityAudit.acquireCodeSign(path);
    hilog.info(0x0000, TAG, 'Succeeded in queryCodeSign.');
    // ...
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'acquireCodeSign failed: %{public}d %{public}s', e.code, e.message);
    // ...
  }
  ```
