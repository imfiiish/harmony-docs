---
title: "Local System Integrity Check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-sysintegrity-check-onlocal
fileName: devicesecurity-sysintegrity-check-onlocal
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Safety Detection"
updated: "2026-12-02 11:53:15"
---
# Local System Integrity Check

#### Use Cases

When not connected to the Device Security server, an app calls the [checkSysIntegrityOnLocal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectchecksysintegrityonlocal) API of Device Security Kit to obtain the system integrity check result and determine whether the device environment is secure, for example, whether the device environment has been jailbroken or the device is a non-real device.

The app can evaluate how to perform service operations based on the check result.

- The system integrity check result can be used as one of the system security proofs. You should consider relevant risks caused by possibly incorrect check results and the impacts to users. You are advised not to use the check result as the only proof to determine whether the current device is secure. You are advised to take extra measures to further reduce risks.
- This function is used only in scenarios where the Device Security server cannot be accessed.

#### Constraints

- The local system integrity check capability is supported on phones, tablets, PCs/2-in-1 devices, and wearables.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/Qa_FvM6eTuieGwt5IQH4xA/en-us_image_0000002828669631.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A807027198E917EB2EE23C6206AF06AD3EB91C4B4003C449E995661AE5AC2F9)

**Process description:**

1. Your app calls the [checkSysIntegrityOnLocal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectchecksysintegrityonlocal) API to send a local system integrity check request.
2. When receiving the request, Device Security Kit collects the required data to perform system integrity check.
3. The check result is returned to your app through the [checkSysIntegrityOnLocal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectchecksysintegrityonlocal) API.
4. Your app processes the service based on the check result. If the check result is **false**, you need to check the risk type in **detail** and determine whether to notify the user based on the risk type and your app's security requirements.

- The local system integrity check result can be used as one of the system security proofs. You should consider relevant risks caused by possibly incorrect check results and the impacts to users. You are advised not to use the check result as the only proof to determine whether the current device is secure. It's better to take extra measures to further reduce risks.
- To improve user experience when notifying users within the app, consider using friendly messages like:
  Your device might be at risk or running in an insecure environment. Please exercise caution when using the XXX feature.

#### API Description

The following table lists the system integrity check API, which is an ArkTS API. For more information about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectchecksysintegrityonlocal).

| API | Description |
| --- | --- |
| [checkSysIntegrityOnLocal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectchecksysintegrityonlocal)(): Promise<string> | Checks system integrity. |

#### Development Procedure

Ensure that you have enabled [SafetyDetect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-deviceverify-activateservice) and [requested the profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-profile-0000002270709473).

1. Import the Device Security Kit module and related public modules.
  ```
  import { safetyDetect } from '@kit.DeviceSecurityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [checkSysIntegrityOnLocal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-safetydetectenhanced-api#safetydetectchecksysintegrityonlocal) API to obtain the local system integrity check result.
  ```
  const TAG = 'SafetyDetectJsTest';
  
  // Request local system integrity check and process the result.
  try {
    hilog.info(0x0000, TAG, 'CheckSysIntegrityOnLocal begin.');
    const result: string = await safetyDetect.checkSysIntegrityOnLocal();
    hilog.info(0x0000, TAG, 'Succeeded in checkSysIntegrityOnLocal: %{public}s', result);
    // ...
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'CheckSysIntegrityOnLocal failed: %{public}d %{public}s', e.code, e.message);
    // ...
  }
  ```
3. Process the service in your app based on the check result. If the check result is **false**, you can determine whether to remind the user of the risks based on your security requirements.
