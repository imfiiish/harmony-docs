---
title: "URL Check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-devicesecurity-urlthreat-check
fileName: atomic-devicesecurity-urlthreat-check
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Security > Device Security > Safety Detection"
updated: "2026-11-19 02:50:33"
---
# URL Check

#### Use Cases

An app calls the [checkUrlThreat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectcheckurlthreat) API of Device Security Kit to check whether a URL is malicious, and notifies the user or blocks the URL based on the check result.

Typical scenario: When a user visits a URL, this API checks whether the URL is malicious. If so, you can either warn the user of the risk or block the URL.

#### Constraints

- The URL check capability is supported on phones, tablets, and PCs/2-in-1 devices. Starting from version 5.1.0(18), it's also supported on wearables.
- Each app can call the API for up to 10,000 times per day on each device. A maximum of five concurrent calls are supported on each device.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/RfkHAQnWTJupEIXmLUzJKw/en-us_image_0000002816146923.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FEDC7FFD4D1F772FD5DFDEAAFED8FC0CE9A8F80D131B83D26C8275A718944EF)

**Process description:**

1. Your app calls the [checkUrlThreat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectcheckurlthreat) API to pass the URL to be checked and obtain the check result.
  Device Security Kit sends the request to the Huawei server to check for URL threats and returns the check result (**NORMAL**, **PHISHING**, **MALWARE**, or **OTHERS**) to your app.
2. Your app determines the service processing policy based on the check result.

#### API Description

The following table lists the URL check API, which is an ArkTS API. For more information about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectcheckurlthreat).

| API | Description |
| --- | --- |
| [checkUrlThreat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectcheckurlthreat)(req: [UrlCheckRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#urlcheckrequest)): Promise<[UrlCheckResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#urlcheckresponse)> | Checks for URL threats. |

#### Development Procedure

Ensure that you have enabled [SafetyDetect](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-devicesecurity-deviceverify-activateservice) and [requested the profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-profile-0000002270709473).

1. Import the Device Security Kit module and related public modules.
  ```
  import { safetyDetect } from '@kit.DeviceSecurityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [checkUrlThreat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectcheckurlthreat) API to obtain the URL check result.
  This API involves device-cloud synergy and time-consuming operations such as network connection. Therefore, do not execute this API in the UI thread, in order to avoid UI thread blocking.
  ```
  const TAG = 'SafetyDetectJsTest';
  
  // Request URL check and process the result.
  let req : safetyDetect.UrlCheckRequest = {
    urls : ['https://test1.com']
  };
  try {
    hilog.info(0x0000, TAG, 'CheckUrlThreat begin.');
    const data: safetyDetect.UrlCheckResponse = await safetyDetect.checkUrlThreat(req);
    hilog.info(0x0000, TAG, 'Succeeded in checkUrlThreat: %{public}s %{public}d', data.results[0].url, data.results[0].threat);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'CheckUrlThreat failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
