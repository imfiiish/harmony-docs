---
title: "Subscribing to Super Privacy Mode and Policy Change Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-subscribe-superprivacypolicy
fileName: devicesecurity-subscribe-superprivacypolicy
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Super privacy mode"
updated: "2026-12-02 11:53:15"
---
# Subscribing to Super Privacy Mode and Policy Change Events

#### Use Cases

Since 26.0.0, Super Privacy mode supports the capability of subscribing to Super Privacy policy change events.

Super Privacy mode allows you to instantly block access to sensitive components such as the camera, microphone, and location access. The components controlled by this mode will be dynamically adjusted with version updates. Apps can call the API provided by Device Security Kit to obtain the real-time listener for Super Privacy mode status changes and updates to the policies of various privacy sensors.

#### Constraints

This feature requires that the Super Privacy option be available on the device. To check the option, go to **Settings** > **Privacy & security** > **Super Privacy** on the device.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/8P10KvhHTlCrnEUl72X8ag/en-us_image_0000002800269764.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F8BB6ED929595812D25F9AABD73463D1A03D806A1F3306C9A496578646DCC5E)

**Process description:**

1. Your app calls the [onSuperPrivacyModeOrPolicyChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#onsuperprivacymodeorpolicychange) API to subscribe to the Super Privacy mode status and policy change events.
2. Device Security Kit calls the callback function to notify your app of the status change.
3. Your app processes services based on the current Super Privacy mode status and policy.
4. Your app unsubscribes from Super Privacy policy change events when the Super Privacy mode status and policy are no longer needed.

#### API Description

The following table lists the APIs for subscribing to and unsubscribing from Super Privacy mode status or policy change events. For details, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api).

| API | Description |
| --- | --- |
| [onSuperPrivacyModeOrPolicyChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#onsuperprivacymodeorpolicychange)(callback: Callback<[SuperPrivacyPolicyInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#superprivacypolicyinfo)>): void | Subscribes to Super Privacy mode status or policy change events. |
| [offSuperPrivacyModeOrPolicyChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#offsuperprivacymodeorpolicychange)(callback?: Callback<[SuperPrivacyPolicyInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#superprivacypolicyinfo)>): void | Unsubscribes from Super Privacy mode or policy change events. |

#### Development Procedure

1. Import the SuperPrivacyMode module and related public modules.
  ```
  import { superPrivacyMode } from '@kit.DeviceSecurityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Define the callback function triggered when the Super Privacy mode or policy changes.
  ```
  const superPrivacyPolicyChangedCallback = (policyInfo: superPrivacyMode.SuperPrivacyPolicyInfo): void => {
    hilog.info(DOMAIN, TAG, `super privacy mode or policy changed`);
    hilog.info(DOMAIN, TAG, `Super privacy mode = ${policyInfo.superPrivacyMode}`);
    hilog.info(DOMAIN, TAG, `Super privacy policies = ${JSON.stringify(policyInfo.superPrivacyPolicies)}`);
    // ...
  }
  ```
3. Call the [onSuperPrivacyModeOrPolicyChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#onsuperprivacymodeorpolicychange) API to subscribe to the Super Privacy mode or policy change events.
  ```
  const DOMAIN = 0x0000;
  const TAG = 'SuperPrivacyModeTest';
  ```
  ```
  hilog.info(DOMAIN, TAG, 'start register super privacy mode or policy changed listener');
  try {
    superPrivacyMode.onSuperPrivacyModeOrPolicyChange(superPrivacyPolicyChangedCallback);
    hilog.info(DOMAIN, TAG, 'register super privacy mode or policy change listener success');
    // ...
  } catch (err) {
    hilog.error(DOMAIN, TAG, `register super privacy mode or policy changed listener failed, errCode:${err?.code}, errMessage:${err?.message}`);
    // ...
  }
  ```
4. Call the [offSuperPrivacyModeOrPolicyChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#offsuperprivacymodeorpolicychange) API to unsubscribe from the Super Privacy mode or policy change events.
  ```
  const DOMAIN = 0x0000;
  const TAG = 'SuperPrivacyModeTest';
  ```
  ```
  hilog.info(DOMAIN, TAG, 'start unregister super privacy mode or policy changed listener');
  try {
    superPrivacyMode.offSuperPrivacyModeOrPolicyChange(superPrivacyPolicyChangedCallback);
    hilog.info(DOMAIN, TAG, 'unregister super privacy mode or policy changed listener success');
    // ...
  } catch (err) {
    hilog.error(DOMAIN, TAG, `unregister super privacy mode or policy changed listener failed, errCode:${err?.code}, errMessage:${err?.message}`);
    // ...
  }
  ```
