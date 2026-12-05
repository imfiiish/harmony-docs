---
title: "Mobile Number Quick Verification Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-getphonenumber
fileName: scenario-fusion-button-getphonenumber
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-specific Buttons"
updated: "2026-12-02 11:48:35"
---
# Mobile Number Quick Verification Button

#### Use Cases

Your app can leverage the mobile number quick verification button to request users' mobile numbers after their consent so that you can provide specific services in scenarios where it is necessary to obtain user mobile numbers, as defined in the [Provisions on the Scope of Necessary Personal Information for Common Types of Mobile Internet Apps](https://appinchina.co/government-documents/notice-on-issuing-the-regulations-on-the-scope-of-necessary-personal-information-for-common-types-of-mobile-internet-applications/) (third-party website content, for which Huawei does not provide any guarantee and bears no responsibility). For details, please refer to [Use Cases](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-phonenumber#use-cases).

Run the sample code and click the button for quickly verifying a mobile number to start the verification page. For details about the complete scenario, please refer to [Obtaining the Mobile Number](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-phonenumber).

#### Constraints

The mobile number quick verification button is supported on phones, tablets, and PCs/2-in-1 devices. Support for TVs is available starting from 5.1.0(18), and for cars starting from 26.0.1.

User authorization is required only when your app or atomic service is used for the first time. When it is accessed again, only the mobile number is verified and the number cannot be changed.

#### Prerequisites

For app development, please refer to [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-phonenumber#prerequisites).

For atomic service development, please refer to [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-phonenumber#prerequisites).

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
              // OpenType.GET_PHONE_NUMBER indicates that the button is used to verify a mobile number quickly.
              openType: functionalButtonComponentManager.OpenType.GET_PHONE_NUMBER,
              label: 'Verify mobile number',
              // Adjust the button style.
              styleOption: {
                styleConfig: new functionalButtonComponentManager.ButtonConfig()
                  .fontSize(20)
              }
            },
            // When OpenType is set to GET_PHONE_NUMBER, the callback must be onGetPhoneNumber.
            controller: new functionalButtonComponentManager.FunctionalButtonController()
              .onGetPhoneNumber((err, data) => {
                if (err) {
                  // Error processing.
                  hilog.error(0x0000, 'testTag', 'Failed to authenticate, error: %{public}d %{public}s', err.code, err.message);
                  return;
                }
                // Success processing.
                hilog.info(0x0000, 'testTag', 'succeeded in authenticating');
                // Authorization code processing.
                let authorizationCode = data.code;
              })
          })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
  - Set **openType** to **functionalButtonComponentManager.OpenType.GET_PHONE_NUMBER** to specify the purpose of the button as to quickly verify mobile numbers.
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onGetPhoneNumber**.
  - If the call is successful, you can obtain the real mobile number based on the authorization code (valid for five minutes) in the callback. For details, please refer to [Server-Side Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-phonenumber#server-side-development).
  - You can use the custom **Modifier** to set the button style. For details, please refer to the [example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#example-1-using-a-custom-modifier-to-set-the-style-for-a-scenario-specific-button).
  For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
