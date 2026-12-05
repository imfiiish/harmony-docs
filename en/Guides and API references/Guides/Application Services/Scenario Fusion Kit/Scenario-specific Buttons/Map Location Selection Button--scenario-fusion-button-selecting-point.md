---
title: "Map Location Selection Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-selecting-point
fileName: scenario-fusion-button-selecting-point
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-specific Buttons"
updated: "2026-12-02 11:49:16"
---
# Map Location Selection Button

#### Use Cases

You can call the map location selection button component to show the Map Kit page for users to select a location on the map and obtain the selected location information.

Run the sample code and tap **Select map location**. The page for location selection is displayed.

#### Constraints

This button is supported on phones and tablets. Support for PCs/2-in-1 devices is available starting from 5.0.1(13).

#### Prerequisites

For details, please refer to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-config-agc).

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
              // OpenType.CHOOSE_LOCATION indicates that the button is used to select a location on the map.
              openType: functionalButtonComponentManager.OpenType.CHOOSE_LOCATION,
              label: 'Select map location',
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
            // When OpenType is set to CHOOSE_LOCATION, the callback must be onChooseLocation.
            controller: new functionalButtonComponentManager.FunctionalButtonController()
              .onChooseLocation((err, data) => {
                if (err) {
                  // Error processing.
                  hilog.error(0x0000, 'testTag', 'Failed to choose location, error: %{public}d %{public}s', err.code, err.message);
                  return;
                }
                // Success processing.
                hilog.info(0x0000, 'testTag', 'succeeded in choosing location');
                // Obtain the location selected on the map.
                let name: string = data.name;
                let address: string = data.address;
                let longitude: number = data.longitude;
                let latitude: number = data.latitude;
              })
          })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
  **Note:**
  - Set **openType** to **functionalButtonComponentManager.OpenType.CHOOSE_LOCATION** to specify the purpose of the button as to select a location on the map.
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onChooseLocation**.
  - You can use the custom **Modifier** to set the button style. For details, please refer to the [example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#example-1-using-a-custom-modifier-to-set-the-style-for-a-scenario-specific-button).
  For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
