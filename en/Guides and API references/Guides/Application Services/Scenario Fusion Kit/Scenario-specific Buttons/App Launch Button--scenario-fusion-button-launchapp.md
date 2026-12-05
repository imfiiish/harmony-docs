---
title: "App Launch Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-launchapp
fileName: scenario-fusion-button-launchapp
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-specific Buttons"
updated: "2026-12-02 11:48:56"
---
# App Launch Button

#### Use Cases

You can call the app launch button component to redirect a user to another app.

Run the sample code and tap **Open APP**. The confirmation page is displayed. If you tap **Allow**, you will be redirected to that app.

Whether and how to display a pop-up is subject to the implementation of the target app.

#### Constraints

The app launch button is supported on phones, tablets, and PCs/2-in-1 devices. Support for TVs is available starting from 5.1.0(18), and for cars starting from 26.0.1.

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
              // OpenType.LAUNCH_APP indicates that the button is used to launch an app.
              openType: functionalButtonComponentManager.OpenType.LAUNCH_APP,
              label: 'Open APP',
              // When OpenType is set to functionalButtonComponentManager.OpenType.LAUNCH_APP, appParam is mandatory.
              appParam: {
                bundleName: 'xxx',
                abilityName: 'xxx'
              },
              // Adjust the button style.
              styleOption: {
                styleConfig: new functionalButtonComponentManager.ButtonConfig()
                  .fontSize(20)
              }
            },
            // When OpenType is set to LAUNCH_APP, the callback must be onLaunchApp.
            controller: new functionalButtonComponentManager.FunctionalButtonController().onLaunchApp((err) => {
              if (err) {
                // Error processing.
                hilog.error(0x0000, 'testTag', 'Failed to launch app, error: %{public}d %{public}s', err.code, err.message);
                return;
              }
              // Success processing. In this case, no value is returned.
              hilog.info(0x0000, 'testTag', 'succeeded in launching app');
            })
          })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
  - Set **openType** to **functionalButtonComponentManager.OpenType.LAUNCH_APP** to specify the purpose of the button as to open an app.
  - When **openType** is set to **functionalButtonComponentManager.OpenType.LAUNCH_APP**, **appParam** is mandatory.
  - In the value, **bundleName** indicates the package name and **abilityName** indicates the ability name.
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onLaunchApp**.
  - You can use the custom **Modifier** to set the button style. For details, please refer to the [example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#example-1-using-a-custom-modifier-to-set-the-style-for-a-scenario-specific-button).
  For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
