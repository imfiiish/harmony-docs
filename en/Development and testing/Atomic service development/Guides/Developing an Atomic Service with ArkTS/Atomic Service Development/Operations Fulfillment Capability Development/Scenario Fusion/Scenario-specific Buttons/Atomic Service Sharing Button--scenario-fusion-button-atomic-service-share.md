---
title: "Atomic Service Sharing Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/scenario-fusion-button-atomic-service-share
fileName: scenario-fusion-button-atomic-service-share
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Scenario Fusion > Scenario-specific Buttons"
updated: "2026-11-19 02:50:28"
---
# Atomic Service Sharing Button

#### Use Cases

The atomic service sharing button is supported since version 6.0.0(20).

You can call this button in your released atomic service to launch the atomic service sharing page.

This button is available only for **atomic services**. For other scenarios, error code [10004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion#section10004-system-internal-error), [10006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion#section10006-failed-to-obtain-shared-data), [10008](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion#section10008-caller-not-an-atomic-service), or [1007601001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion#section1007601001-invalid-sharing-parameter-value) will be returned.

#### Prerequisites

For details, please refer to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-preparations).

#### Constraints

The atomic service sharing button is available on phones and tablets, and newly supports PCs/2-in-1 devices from version 6.1.0(23) onwards.

#### Display Effect

A user taps the **Share atomic service** button to open the sharing page and select a sharing mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/1FpRpCNBS0aucXAJ1qKCug/en-us_image_0000002816146949.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=50DA398A8855F8CCAE4A39DE540369DDCE4EC37AE13B4EA54476AD73D8352E32)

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
              // OpenType.SHARE indicates that the button is used to display the sharing page.
              openType: functionalButtonComponentManager.OpenType.SHARE,
              label: 'Share atomic service',
              shareParam: {
                previewUri: '',
                description: ''
              },
              // Adjust the button style.
              styleOption: {
                styleConfig: new functionalButtonComponentManager.ButtonConfig()
                  .fontSize(20)
              }
            },
            // When OpenType is set to SHARE, the callback must be onShare.
            controller: new functionalButtonComponentManager.FunctionalButtonController()
              .onShare((err) => {
                if (err) {
                  // Error processing.
                  hilog.error(0x0000, 'testTag', 'Failed to pull up the sharing page, error: %{public}d %{public}s', err.code, err.message);
                  return;
                }
                // Success processing.
                hilog.info(0x0000, 'testTag', 'succeeded in pulling up the sharing page');
              })
          })
        }.width('100%')
      }.height('100%')
    }
  }
  ```
  - Set **openType** to **functionalButtonComponentManager.OpenType.SHARE** to specify the purpose of the button as to share an atomic service.
  - The **description** parameter is of the string type and has no length validation.
  - The **previewUri** parameter is of the string type and has no length validation.
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onShare**.
  - You can use the custom **Modifier** to set the button style. For details, please refer to the [example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#example-1-using-a-custom-modifier-to-set-the-style-for-a-scenario-specific-button).
  For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
