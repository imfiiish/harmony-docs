---
title: "Subscribes to Super Privacy mode change events."
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-subscribe-superprivacymode
fileName: devicesecurity-subscribe-superprivacymode
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Super privacy mode"
updated: "2026-12-02 11:53:12"
---
# Subscribes to Super Privacy mode change events.

#### Use Cases

Starting from version 6.0.2(22), the function of subscribing to Super Privacy mode change events is supported.

The Super Privacy mode allows users to disable sensitive components with just one tap. Currently, the sensitive components managed by the Super Privacy mode include the location service, camera, and microphone, and will be adjusted with the version evolution. Apps can call the API provided by Device Security Kit to listen for the Super Privacy status.

#### Constraints

This feature requires that the Super Privacy option be available on the device. To check the option, go to **Settings** > **Privacy & security** > **Super Privacy** on the device.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/chn1auqyR1ueKKJ6YK7ygQ/en-us_image_0000002828669649.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA5330D522EC23EAE30810F38579FC0343CC5A16F423FF593DFC0B6826A5E7C4)

**Process description:**

1. Your app calls the [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#onsuperprivacymodechange) API to subscribe to the Super Privacy mode change events.
2. Device Security Kit calls the callback function to notify your app of the mode change.
3. Your app processes services based on the current Super Privacy mode.
4. Your app unsubscribes from Super Privacy mode change events when the Super Privacy mode is no longer needed.

#### API Description

The following table lists the APIs for subscribing to and unsubscribing from Super Privacy mode change events. For details, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api).

| API | Description |
| --- | --- |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#onsuperprivacymodechange)(type: 'superPrivacyModeChange', callback: Callback<[SuperPrivacyMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#superprivacymode-1)>): void | Subscribes to Super Privacy mode change events. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#offsuperprivacymodechange)(type: 'superPrivacyModeChange', callback?: Callback<[SuperPrivacyMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#superprivacymode-1)>): void | Unsubscribes from Super Privacy mode change events. |

#### Development Procedure

1. Import the SuperPrivacyMode module and related public modules.
  ```
  import { superPrivacyMode } from '@kit.DeviceSecurityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Define the callback function triggered when the Super Privacy mode changes.
  ```
  const superPrivacyChangedCallback = (mode: superPrivacyMode.SuperPrivacyMode): void => {
    hilog.info(DOMAIN, TAG, `super privacy mode changed, mode = ${mode}`);
    // ...
  }
  ```
3. Call the [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#onsuperprivacymodechange) API to subscribe to the Super Privacy mode change events.
  ```
  const DOMAIN = 0x0000;
  const TAG = 'SuperPrivacyModeTest';
  ```
  ```
  hilog.info(DOMAIN, TAG, 'start register super privacy mode changed listener');
  try {
    superPrivacyMode.on('superPrivacyModeChange', superPrivacyChangedCallback);
    hilog.info(DOMAIN, TAG, 'register super privacy mode change listener success');
    // ...
  } catch (err) {
    hilog.error(DOMAIN, TAG, `register super privacy changed listener failed, errCode:${err?.code}, errMessage:${err?.message}`);
    // ...
  }
  ```
4. Call the [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-superprivacymode-api#offsuperprivacymodechange) API to unsubscribe from the Super Privacy mode change events.
  ```
  const DOMAIN = 0x0000;
  const TAG = 'SuperPrivacyModeTest';
  ```
  ```
  hilog.info(DOMAIN, TAG, 'start unregister super privacy mode changed listener');
  try {
    superPrivacyMode.off('superPrivacyModeChange', superPrivacyChangedCallback);
    subscribeCallback_ = null;
    // ...
  } catch (err) {
    hilog.error(DOMAIN, TAG, `unregister super privacy changed listener failed, errCode:${err?.code}, errMessage:${err?.message}`);
    // ...
  }
  ```
