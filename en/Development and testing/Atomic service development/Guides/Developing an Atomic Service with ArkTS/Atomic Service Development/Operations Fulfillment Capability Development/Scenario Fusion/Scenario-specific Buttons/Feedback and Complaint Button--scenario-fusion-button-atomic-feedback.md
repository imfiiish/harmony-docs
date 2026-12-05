---
title: "Feedback and Complaint Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/scenario-fusion-button-atomic-feedback
fileName: scenario-fusion-button-atomic-feedback
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Scenario Fusion > Scenario-specific Buttons"
updated: "2026-11-19 02:50:29"
---
# Feedback and Complaint Button

#### Use Cases

The feedback and complain button is supported since version 6.0.0(20).

You can call this button in your atomic service to launch the feedback and complain page.

This button is available only for atomic services. For other scenarios, error code [10008](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion#section10008-caller-not-an-atomic-service) will be returned.

#### Prerequisites

For details, please refer to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-preparations).

#### Constraints

The feedback and complain button is available on phones and tablets, and newly supports PCs/2-in-1 devices from version 6.1.0(23) onwards.

#### Display Effect

A user taps the **Feedback and complain** button to open the feedback and complain page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/c3wpAopHT0OWtGTSYjv8xg/en-us_image_0000002787187424.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6F99E595A8382D0EBB39C180365051C1D252015BAA77D70E3E2A8FDCB937492)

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
              // OpenType.FEEDBACK indicates that the button is used to open the feedback and complaint page.
              openType: functionalButtonComponentManager.OpenType.FEEDBACK,
              label: 'Feedback and complain',
              // Adjust the button style.
              styleOption: {
                styleConfig: new functionalButtonComponentManager.ButtonConfig()
                  .fontSize(20)
              }
            },
            // When OpenType is set to FEEDBACK, the callback must be onFeedback.
            controller: new functionalButtonComponentManager.FunctionalButtonController()
              .onFeedback((err) => {
                if (err) {
                  // Error processing.
                  hilog.error(0x0000, 'testTag', 'Failed to pull up the feedback page, error: %{public}d %{public}s', err.code, err.message);
                  return;
                }
                // Success processing.
                hilog.info(0x0000, 'testTag', 'succeeded in pulling up the feedback page');
              })
          })
        }.width('100%')
      }.height('100%')
    }
  }
  ```
  - Set **openType** to **functionalButtonComponentManager.OpenType.FEEDBACK** to specify the purpose of the button as to report feedback and complaints.
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onFeedback**.
  - You can use the custom **Modifier** to set the button style. For details, please refer to the [example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#example-1-using-a-custom-modifier-to-set-the-style-for-a-scenario-specific-button).
  For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
