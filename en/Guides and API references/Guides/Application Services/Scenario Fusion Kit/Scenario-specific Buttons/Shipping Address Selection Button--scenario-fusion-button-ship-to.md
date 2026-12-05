---
title: "Shipping Address Selection Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-ship-to
fileName: scenario-fusion-button-ship-to
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-specific Buttons"
updated: "2026-12-02 11:49:10"
---
# Shipping Address Selection Button

#### Use Cases

You can call the shipping address selection button component to show the page for users to select a shipping address and obtain the selected address.

Run the sample code and tap **Select shipping address**. Saved shipping addresses are displayed for you to select. You can also tap **Manage addresses** to access the address adding page. For details, please refer to [Obtaining the Shipping Address](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-choose-address-dev).

#### Constraints

This button is supported on phones, tablets, PCs, and 2-in-1 devices. In addition, starting from API version 26.0.0, it is also supported on TVs.

#### Prerequisites

For app development, please refer to [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-choose-address-dev#prerequisites).

For atomic service development, please refer to [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-choose-address#prerequisites).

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
              // OpenType.CHOOSE_ADDRESS indicates that the button is used to select a shipping address.
              openType: functionalButtonComponentManager.OpenType.CHOOSE_ADDRESS,
              label: 'Select shipping address',
              // Adjust the button style.
              styleOption: {
                bgColor: functionalButtonComponentManager.ColorType.DEFAULT,
                size: functionalButtonComponentManager.SizeType.DEFAULT,
                plain: false,
                disabled: false,
                loading: false,
                hoverClass: functionalButtonComponentManager.HoverClassType.HOVER_CLASS,
                hoverStartTime: 0,
                hoverStayTime: 0,
                styleConfig: new functionalButtonComponentManager.ButtonConfig()
                  .fontSize(20)
              }
            },
            // When OpenType is set to CHOOSE_ADDRESS, the callback must be onChooseAddress.
            controller: new functionalButtonComponentManager.FunctionalButtonController()
              .onChooseAddress((err, data) => {
                if (err) {
                  // Error processing.
                  hilog.error(0x0000, 'testTag', 'Failed to choose address, error: %{public}d %{public}s', err.code, err.message);
                  return;
                }
                // Success processing.
                hilog.info(0x0000, 'testTag', 'succeeded in choosing address');
                // Obtain address information.
                let userName: string = data.userName;
                let mobileNumber: string = data.mobileNumber as string;
                let countryCode: string = data.countryCode as string;
                let provinceName: string = data.provinceName as string;
                let cityName: string = data.cityName as string;
                let districtName: string = data.districtName as string;
                let streetName: string = data.streetName as string;
                let detailedAddress: string = data.detailedAddress;
              })
          })
        }.width('100%')
      }.height('100%')
    }
  }
  ```
  **Note:**
  - Set **openType** to **functionalButtonComponentManager.OpenType.CHOOSE_ADDRESS** to specify the purpose of the button as to select a shipping address.
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onChooseAddress**.
  - You can use the custom **Modifier** to set the button style. For details, please refer to the [example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#example-1-using-a-custom-modifier-to-set-the-style-for-a-scenario-specific-button).
  For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
