---
title: "Getting Started"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-preparations-guide
fileName: nearlink-preparations-guide
lang: en
section: "Guides and API references > Guides > System > Network > Connectivity Kit > NearLink"
updated: "2026-12-02 11:53:06"
---
# Getting Started

Before developing a NearLink application, complete preparations such as device confirmation, environment setup, and permission request. You can also use the query APIs to confirm that the device supports NearLink and that the NearLink switch is turned on. Before development, you are advised to read the descriptions of service UUIDs, event subscription, SSAP property descriptors, and device addresses in [NearLink FAQs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq-guide).

#### Pre-Development Check

1. First, confirm that the device supports NearLink. To confirm, go to Settings > NearLink & Bluetooth (on some products or system versions, this may be Settings > Multi-Device Collaboration) and check whether the NearLink option is present. If the option is absent, the device does not support NearLink.
2. Refer to Application Development Preparation to complete basic preparations such as developer registration, application creation, development environment setup, and signing information configuration before proceeding with the following development activities.

#### Requesting NearLink Permissions

You need to dynamically request the NearLink permission ohos.permission.ACCESS_NEARLINK in your application, including declaring the permission in the application configuration file and requesting authorization from the user. This permission uses the user_grant authorization mode. The procedure is as follows:

1. Declare the permission in the module.json5 configuration file. For details, see Declaring Permissions.
2. Request authorization from the user when the application starts. For details, see Requesting User Authorization.

- It is recommended that you complete the permission request once when the Ability is created and check the authorization result (authResults). If the user rejects the request, calling a NearLink API that requires the ohos.permission.ACCESS_NEARLINK permission returns error 201 (permission verification failed).
- For the permission behavior of event subscription APIs, see NearLink FAQs > Permission Requirements for Event Subscription APIs. Subscribing without the permission does not report an error, but no events are received.

#### Querying Whether a Device Supports NearLink

Since not all devices support NearLink, you can actively query whether the current device supports NearLink before using NearLink-related features.

#### Available APIs

The following table lists the API for querying whether a device supports NearLink. For the complete API description and sample code, see [@ohos.nearlink.manager (Basic NearLink Management Capability)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-manager).

| Name | Description |
| --- | --- |
| isNearLinkSupported(): boolean | Actively queries whether the current device supports NearLink. |

#### How to Develop

1. Import the required modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { manager } from '@kit.ConnectivityKit';
  ```
2. Query whether the current device supports NearLink.
  ```
  try {
    let supported: boolean = manager.isNearLinkSupported();
    // ...
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```

#### Querying the NearLink Switch State

Before using NearLink, you must manually enable NearLink in **Settings**. You can obtain the NearLink switch state through active query or event subscription. When the NearLink switch state changes to STATE_ON, you can proceed with the corresponding service process.

#### Available APIs

Two methods are provided for obtaining the NearLink switch state: active query and event subscription. For the complete API description and sample code, see [@ohos.nearlink.manager (Basic NearLink Management Capabilities)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-manager).

| Name | Description |
| --- | --- |
| getState(): NearlinkState | Actively queries the NearLink switch state. |
| onStateChange(callback: Callback<NearlinkState>): void | Subscribes to NearLink switch state change events. This API uses a callback to return the result asynchronously. |
| offStateChange(callback?: Callback<NearlinkState>): void | Unsubscribes from NearLink switch state change events. This API uses a callback to return the result asynchronously. |

#### How to Develop

1. Import the required modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { manager } from '@kit.ConnectivityKit';
  ```
2. Query the NearLink switch state.
  ```
  try {
    let state: manager.NearlinkState = manager.getState();
    // ...
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
3. Subscribe to NearLink switch state changes.
  ```
  try {
    manager.onStateChange((state: manager.NearlinkState) => {
      hilog.info(0x0000, 'testTag', `NearLink state changed: ${state}`);
      // ...
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
4. Unsubscribe from NearLink switch state changes.
  ```
  try {
    manager.offStateChange();
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
