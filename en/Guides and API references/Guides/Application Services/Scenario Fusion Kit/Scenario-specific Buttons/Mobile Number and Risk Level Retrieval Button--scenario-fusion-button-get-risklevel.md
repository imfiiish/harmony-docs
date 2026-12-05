---
title: "Mobile Number and Risk Level Retrieval Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-get-risklevel
fileName: scenario-fusion-button-get-risklevel
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-specific Buttons"
updated: "2026-12-02 11:49:19"
---
# Mobile Number and Risk Level Retrieval Button

#### Use Cases

Since version 6.0.2(22), Scenario Fusion Kit provides the button that can obtain the mobile number and risk level of a user.

You can integrate this button into your app as needed. It will first obtain an authorization code, which is then used to obtain a user's mobile number and risk level. With this information, your app can detect and implement risk control over malicious accounts, thereby safeguarding your app. For details about obtaining risk level information, please refer to [Obtaining a User's Risk Level Through Other Ways for HUAWEI ID Sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-on-demand-acquisition).

#### Constraints

This button is supported on phones, tablets, PCs/2-in-1 devices, and TVs. In addition, starting from API version 26.0.1, the button is also supported on cars.

#### Prerequisites

App development: You have successfully requested the scope for obtaining users' mobile numbers and the permission for obtaining the risk level. For details, please refer to [Requesting Scopes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-config-permissions) and [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-on-demand-acquisition#prerequisites).

Atomic service development: You have successfully requested the scope for obtaining users' mobile numbers and the permission for obtaining the risk level. For details, please refer to [Requesting Scopes](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-permissions) and [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-risklevel#prerequisites).

#### Development Procedure

1. Import the Scenario Fusion Kit module and related common modules.
  ```
  import { FunctionalButton, functionalButtonComponentManager } from '@kit.ScenarioFusionKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Declare FunctionalButton in the container, set **openType** for the button, and configure the callback.
  ```
  @Entry
  @Component
  struct Index {
    build() {
      Row() {
        Column() {
          // Build an instance of the FunctionalButton component.
          FunctionalButton({
            params: {
              // OpenType.GET_PHONE_NUMBER_AND_RISK_LEVEL indicates that the button is used to obtain a user's mobile number and the corresponding risk level.
              openType: functionalButtonComponentManager.OpenType.GET_PHONE_NUMBER_AND_RISK_LEVEL,
              label: 'Obtain mobile number and risk level',
              // Adjust the button style.
              styleOption: {
                styleConfig: new functionalButtonComponentManager.ButtonConfig()
                  .fontSize(20)
              }
            },
            // When OpenType is set to GET_PHONE_NUMBER_AND_RISK_LEVEL, the callback must be onGetPhoneNumberAndRiskLevel.
            controller: new functionalButtonComponentManager.FunctionalButtonController()
              .onGetPhoneNumberAndRiskLevel((data) => {
                if (data?.errCode) {
                  // Error processing.
                  hilog.error(0x0000, 'testTag', 'Failed to authenticate, error: %{public}d %{public}s', data?.errCode, data?.errMsg);
                  return;
                }
                // Success processing.
                hilog.info(0x0000, 'testTag', 'succeeded in authentication');
                // Authorization code processing.
                let authorizationCode = data?.code;
              })
          })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
  - Set **openType** to **functionalButtonComponentManager.OpenType.GET_PHONE_NUMBER_AND_RISK_LEVEL** to specify the purpose of the button as to obtain a user's mobile number and the corresponding risk level.
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onGetPhoneNumberAndRiskLevel**.
  - If the button is triggered successfully, an authorization code is returned in the callback and you can use this code to obtain the user's mobile number and risk level. For details about obtaining risk level information, please refer to [Obtaining a User's Risk Level Through Other Ways for HUAWEI ID Sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-on-demand-acquisition).
  For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
