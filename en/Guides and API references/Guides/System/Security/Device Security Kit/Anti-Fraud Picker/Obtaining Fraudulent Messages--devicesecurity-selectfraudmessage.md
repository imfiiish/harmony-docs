---
title: "Obtaining Fraudulent Messages"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-selectfraudmessage
fileName: devicesecurity-selectfraudmessage
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Anti-Fraud Picker"
updated: "2026-12-02 11:52:56"
---
# Obtaining Fraudulent Messages

#### Use Cases

An app calls the API of Device Security Kit to obtain fraudulent message information for anti-fraud purposes, such as reporting fraudulent messages.

#### Constraints

Currently, this capability is supported only on phones and tablets. It is available only to anti-fraud apps.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/_bjSehuDQUWu2AWXw0MZ1w/en-us_image_0000002828549717.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E9ED8FF758408EFB83CE89DCC674C7CC6190BE8835179A436F22E8A81E1C507)

**Process description:**

1. A user selects the function of reporting fraudulent messages in your app.
2. Your app calls the API of Device Security Kit to start the fraudulent message picker.
3. The user selects fraudulent messages in the fraudulent message picker.
4. Device Security Kit calls the callback function to notify your app of the selection result. Your app then processes the service based on the fraudulent message information.

#### API Description

The following table lists the API for obtaining fraudulent messages. For more information about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-antifraudpicker-api).

| API | Description |
| --- | --- |
| selectFraudMessage(context: common.Context, options?: AntifraudMessageOptions): Promise<AntifraudMessageResult> | Obtains fraudulent message information. |

#### Development Procedure

- When preparing for the development, you need to apply for the **ohos.permission.USE_FRAUD_MESSAGES_PICKER** permission.
- Only apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).
- You need to inform users about the purpose, methods, and scope of data usage.

1. Import the Device Security Kit module and related public modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import antifraudPicker from '@hms.security.antifraudPicker';
  import hilog from '@ohos.hilog';
  import { common } from '@kit.AbilityKit';
  ```
2. Call the **selectFraudMessage** API to obtain the fraudulent message information.
  ```
  const TAG = "AntifraudPickerJsTest";
  
  // Request to obtain the fraudulent message information and process the service.
  let options: antifraudPicker.AntifraudMessageOptions = {
    maxSelectNumber: 5
  };
  try {
    hilog.info(0x0000, TAG, 'SelectFraudMessage begin.');
    let context = this.getUIContext().getHostContext();
    const result: antifraudPicker.AntifraudMessageResult = await antifraudPicker.selectFraudMessage(context, options);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'SelectFraudMessage failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
