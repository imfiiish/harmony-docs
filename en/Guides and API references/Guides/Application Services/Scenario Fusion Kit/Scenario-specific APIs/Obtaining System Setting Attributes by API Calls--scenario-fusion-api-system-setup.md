---
title: "Obtaining System Setting Attributes by API Calls"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-api-system-setup
fileName: scenario-fusion-api-system-setup
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-specific APIs"
updated: "2026-12-02 11:48:56"
---
# Obtaining System Setting Attributes by API Calls

#### Use Cases

Scenario Fusion Kit provides an API for you to obtain system setting attributes such as the Bluetooth, location, Wi-Fi, and screen orientation information attributes.

#### Constraints

This API is supported on phones, tablets, and PCs/2-in-1 devices. Support for wearables and TVs is available starting from 5.1.0(18), and for cars starting from 26.0.1.

#### API Description

The following table describes the API for obtaining system setting attributes. For other APIs, please refer to [atomicService (Convergent Scenario-specific APIs)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice).

| API | Description |
| --- | --- |
| [getSystemSetting](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice#getsystemsetting)(properties?: Array<[SystemSettingType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice#systemsettingtype)>): [SystemSettingInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice#systemsettinginfo) | Obtains system setting attributes such as the Bluetooth, location, Wi-Fi, and device direction information attributes. |

#### Development Procedure

1. Import the Scenario Fusion Kit module and related common modules.
  ```
  import { atomicService } from '@kit.ScenarioFusionKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the API, pass required attributes, and obtain the attribute values.
  ```
  let stateArray: atomicService.SystemSettingType[] =
    ['bluetoothEnabled', 'locationEnabled', 'deviceOrientation', 'wifiEnabled'];
  try {
    let data = atomicService.getSystemSetting(stateArray);
    hilog.info(0x0000, 'testTag', 'succeeded in getting system setting info');
    // These parameters are not in use in this case. You need to implement the parameter processing logic based on your needs.
    let bluetoothEnabled: boolean | undefined = data.bluetoothEnabled;
    let locationEnabled: boolean | undefined = data.locationEnabled;
    let deviceOrientation: string | undefined = data.deviceOrientation;
    let wifiEnabled: boolean | undefined = data.wifiEnabled;
  } catch (error) {
    hilog.error(0x0001, 'testTag', 'Failed to get system setting info, failReason: %{public}d %{public}s', error.code, error.message);
  }
  ```
