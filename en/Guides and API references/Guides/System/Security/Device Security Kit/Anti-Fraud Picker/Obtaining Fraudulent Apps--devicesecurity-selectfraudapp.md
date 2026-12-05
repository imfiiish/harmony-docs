---
title: "Obtaining Fraudulent Apps"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-selectfraudapp
fileName: devicesecurity-selectfraudapp
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Anti-Fraud Picker"
updated: "2026-12-02 11:53:12"
---
# Obtaining Fraudulent Apps

#### Use Cases

An app calls the API of Device Security Kit to obtain fraudulent app information for anti-fraud purposes, such as reporting fraudulent apps.

#### Constraints

Currently, this capability is supported only on phones and tablets. It is available only to anti-fraud apps.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/1JYHy_psTAusqDc1z4GLrg/en-us_image_0000002800269760.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AB861F6E9310621F36FA119E24AD71A74C93D59FE86E2F18E724DF9821476E7)

**Process description:**

1. A user selects the function of reporting fraudulent apps in your app.
2. Your app calls the API of Device Security Kit to start the fraudulent app picker.
3. The user selects fraudulent apps in the fraudulent app picker.
4. Device Security Kit calls the callback function to notify your app of the selection result. Your app then processes the service based on the fraudulent app information.

#### API Description

The following table lists the API for obtaining fraudulent apps. For more information about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-antifraudpicker-api).

| API | Description |
| --- | --- |
| selectFraudApp(context: common.Context, options?: AntifraudAppOptions): Promise<AntifraudAppResult> | Obtains fraudulent app information. |

#### Development Procedure

- When preparing for the development, you need to apply for the **ohos.permission.USE_FRAUD_APP_PICKER** permission.
- Only apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).
- You need to inform users about the purpose, methods, and scope of data usage.

1. Import the Device Security Kit module and related public modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import antifraudPicker from '@hms.security.antifraudPicker';
  import hilog from '@ohos.hilog';
  import { common } from '@kit.AbilityKit';
  ```
2. Call the **selectFraudApp** API to obtain the fraudulent app information.
  ```
  const TAG = 'AntifraudPickerJsTest';
  
  // Request to obtain the fraudulent app information and process the service.
  let options: antifraudPicker.AntifraudAppOptions = {
    maxSelectNumber: 5
  };
  try {
    hilog.info(0x0000, TAG, 'SelectFraudApp begin.');
    let context = this.getUIContext().getHostContext();
    const result: antifraudPicker.AntifraudAppResult = await antifraudPicker.selectFraudApp(context, options);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'SelectFraudApp failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
