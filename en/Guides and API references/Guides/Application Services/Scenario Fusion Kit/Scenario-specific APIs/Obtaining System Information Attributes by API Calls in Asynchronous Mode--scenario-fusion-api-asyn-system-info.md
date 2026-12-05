---
title: "Obtaining System Information Attributes by API Calls in Asynchronous Mode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-api-asyn-system-info
fileName: scenario-fusion-api-asyn-system-info
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-specific APIs"
updated: "2026-12-02 11:48:47"
---
# Obtaining System Information Attributes by API Calls in Asynchronous Mode

#### Use Cases

Scenario Fusion Kit provides an API for you to obtain system information attributes such as the device, network, screen, language, and color mode information attributes.

#### Constraints

This API is supported on phones, tablets, and PCs/2-in-1 devices. Support for wearables and TVs is available starting from 5.1.0(18), and for cars starting from 26.0.1.

#### API Description

The following table describes the API for obtaining system information attributes asynchronously through a promise. For other APIs, please refer to [atomicService (Convergent Scenario-specific APIs)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice).

| API | Description |
| --- | --- |
| [getSystemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice#getsysteminfo)(properties?: Array<[SystemInfoType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice#systeminfotype)>): Promise<[SystemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice#systeminfo)> | Obtains system information including the device, network, screen, language, and color mode information. The method contains input parameters. |

#### Development Procedure

1. Import the Scenario Fusion Kit module and related common modules.
  ```
  import { atomicService } from '@kit.ScenarioFusionKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { window } from '@kit.ArkUI';
  ```
2. Call the API, pass required attributes, and obtain the attribute values.
  ```
  let stateArray: atomicService.SystemInfoType[] =
    ['brand', 'deviceModel', 'screenWidth', 'screenHeight', 'statusBarHeight', 'screenSafeArea', 'language', 'osFullName',
      'fontSizeSetting', 'sdkApiVersion', 'bluetoothEnabled', 'wifiEnabled', 'locationEnabled', 'deviceOrientation',
      'theme', 'windowWidth', 'windowHeight'];
  
  atomicService.getSystemInfo(stateArray).then((data: atomicService.SystemInfo) => {
    hilog.info(0x0000, 'testTag', 'succeeded in getting system info asynchronously');
    // These parameters are not in use in this case. You need to implement the parameter processing logic based on your needs.
    let brand: string | undefined = data.brand;
    let deviceModel: string | undefined = data.deviceModel;
    let screenWidth: number | undefined = data.screenWidth;
    let screenHeight: number | undefined = data.screenHeight;
    let statusBarHeight: number | undefined = data.statusBarHeight;
    let screenSafeArea: window.AvoidArea | undefined = data.screenSafeArea;
    let language: string | undefined = data.language;
    let osFullName: string | undefined = data.osFullName;
    let fontSizeSetting: number | undefined = data.fontSizeSetting;
    let sdkApiVersion: number | undefined = data.sdkApiVersion;
    let bluetoothEnabled: boolean | undefined = data.bluetoothEnabled;
    let wifiEnabled: boolean | undefined = data.wifiEnabled;
    let locationEnabled: boolean | undefined = data.locationEnabled;
    let deviceOrientation: string | undefined = data.deviceOrientation;
    let theme: ColorMode | undefined = data.theme;
    let windowWidth: number | undefined = data.windowWidth;
    let windowHeight: number | undefined = data.windowHeight;
  }).catch((error: BusinessError) => {
    hilog.error(0x0000, 'testTag', 'Failed to get system info asynchronously. Promise error: %{public}d %{public}s', error.code, error.message);
  });
  ```
