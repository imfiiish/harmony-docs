---
title: "Querying the Super Privacy Policy Status"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-getsuperprivacypolicies
fileName: devicesecurity-getsuperprivacypolicies
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Super privacy mode"
updated: "2026-12-02 11:53:05"
---
# Querying the Super Privacy Policy Status

#### Use Cases

Since version 26.0.0, the function of querying the current super privacy policy status on a device is supported.

Super Privacy mode allows you to instantly block access to sensitive components such as the camera, microphone, and location access. The components controlled by this mode will be dynamically adjusted with version updates. Apps can call the API provided by Device Security Kit to obtain the super privacy mode status and the control policies of various privacy sensors.

#### Constraints

This feature requires that the Super Privacy option be available on the device. To check the option, go to **Settings** > **Privacy & security** > **Super Privacy** on the device.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/-RjeCKIdSeSktx2oqrp1uQ/en-us_image_0000002828549721.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4841DE4DD6BCD4240E643DBE55955D559C6D2DE5C603494772D45AC5D4837DB)

**Process description:**

1. Your app calls the [getSuperPrivacyPolicies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#getsuperprivacypolicies) API to query the super privacy mode status and the control policy information.
2. After receiving the request, Device Security Kit returns the super privacy mode status and the control policies of privacy sensors to the app.
3. Your app processes services based on the returned super privacy mode status and control policy information.

#### API Description

The following table lists the API for querying the super privacy policy status. For more information about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api).

| API | Description |
| --- | --- |
| [getSuperPrivacyPolicies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#getsuperprivacypolicies)() : Promise<[SuperPrivacyPolicyInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#superprivacypolicyinfo)> | Queries the super privacy mode status and control policy information. |

#### Development Procedure

1. Import the SuperPrivacyMode module and related public modules.
  ```
  import { superPrivacyMode } from '@kit.DeviceSecurityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [getSuperPrivacyPolicies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#getsuperprivacypolicies) API to query the super privacy mode status and the control policy information.
  ```
  const DOMAIN = 0x0000;
  const TAG = 'SuperPrivacyModeTest';
  ```
  ```
  try {
    const policyInfo = await superPrivacyMode.getSuperPrivacyPolicies();
    hilog.info(DOMAIN, TAG, `Super privacy mode = ${policyInfo.superPrivacyMode}`);
    hilog.info(DOMAIN, TAG, `Super privacy policies = ${JSON.stringify(policyInfo.superPrivacyPolicies)}`);
    // ...
  } catch (err) {
    hilog.error(DOMAIN, TAG, `call getSuperPrivacyPolicies interface failed, errCode:${err?.code}, errMessage:${err?.message}`);
    // ...
  }
  ```
