---
title: "Querying the Super Privacy Mode Status"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-getsuperprivacymode
fileName: devicesecurity-getsuperprivacymode
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Super privacy mode"
updated: "2026-12-02 11:52:56"
---
# Querying the Super Privacy Mode Status

#### Use Cases

Starting from version 6.0.2(22), the function of querying the Super Privacy status on a device is supported.

Super Privacy mode allows you to instantly block access to sensitive components such as the camera, microphone, and location access. The components controlled by this mode will be dynamically adjusted with version updates. Apps can obtain the status of the Super Privacy mode through the API provided by Device Security Kit.

#### Constraints

This feature requires that the Super Privacy option be available on the device. To check the option, go to **Settings** > **Privacy & security** > **Super Privacy** on the device.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/VhyVCY1BTGqAH8IJVQ7QxA/en-us_image_0000002800109826.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=66252BCF38968EB3C088862703A43A2E36584714B07F0EE1B60174101C94981E)

**Process description:**

1. Your app calls the [getSuperPrivacyMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#getsuperprivacymode) API to query the current super privacy mode status.
2. The API of Device Security Kit returns the super privacy mode status to your app.
3. Your app processes services based on the returned super privacy mode status.

#### API Description

The following table lists the API for querying the Super Privacy status. For more information about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api).

| API | Description |
| --- | --- |
| [getSuperPrivacyMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#getsuperprivacymode)() : Promise<[SuperPrivacyMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#superprivacymode-1)> | Queries the Super Privacy mode status. |

#### Development Procedure

1. Import the SuperPrivacyMode module and related public modules.
  ```
  import { superPrivacyMode } from '@kit.DeviceSecurityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [getSuperPrivacyMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#getsuperprivacymode) API to query the super privacy mode status.
  ```
  const DOMAIN = 0x0000;
  const TAG = 'SuperPrivacyModeTest';
  ```
  ```
  let mode: superPrivacyMode.SuperPrivacyMode = superPrivacyMode.SuperPrivacyMode.OFF;
  try {
    mode = await superPrivacyMode.getSuperPrivacyMode();
    hilog.info(DOMAIN, TAG, `Super privacy mode = ${mode}`);
    // ...
  } catch (err) {
    hilog.error(DOMAIN, TAG, `call getSuperPrivacyMode interface failed, errCode:${err?.code}, errMessage:${err?.message}`);
    // ...
  }
  ```
