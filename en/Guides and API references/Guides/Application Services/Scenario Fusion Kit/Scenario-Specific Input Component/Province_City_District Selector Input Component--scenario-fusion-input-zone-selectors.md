---
title: "Province/City/District Selector Input Component"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-input-zone-selectors
fileName: scenario-fusion-input-zone-selectors
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-Specific Input Component"
updated: "2026-12-02 11:48:35"
---
# Province/City/District Selector Input Component

#### Use Cases

The province/city/district selector input component is supported since version 5.1.0(18).

You can call the FunctionalInput component to use the province/city/district selector input function so your app can quickly display a region selection page for users to select a region.

Run the sample code, and tap the **Region** input box. The **Select region** page is displayed for you. After you select a region, the selected information will be filled in the input box.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/S2BTagyVRL6uL6SUVC_E2A/en-us_image_0000002828670445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=94C6264947ACC09D63A4FB01CC61900DC6260454529AAB3CC936EC0953A35C4E)

#### Prerequisites

For details, please refer to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-config-agc).

#### Development Procedure

1. Import the Scenario Fusion Kit module and related common modules.
  ```
  import { FunctionalInput, functionalInputComponentManager } from '@kit.ScenarioFusionKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { SymbolGlyphModifier, TextInputModifier } from '@kit.ArkUI';
  ```
2. Declare FunctionalInput in the container, set **inputType** for the FunctionalInput component, and configure the callback.
  ```
  @Entry
  @Component
  struct Index {
    @State inputContent: string = '';
  
    build() {
      Column() {
        Row() {
          Text('Region').width(64)
          // Build an instance of the FunctionalInput component.
          FunctionalInput({
            params: {
              // InputType.SELECT_DISTRICT indicates the province/city/district selector input type.
              inputType: functionalInputComponentManager.InputType.SELECT_DISTRICT,
              textInputValue: {
                text: this.inputContent,
                placeholder: 'Province, city, district, street'
              },
              // Adjust the TextInput style.
              inputAttributeModifier: new TextInputModifier()
                .fontColor($r('sys.color.ohos_id_color_badge_red'))
                .onChange((value) => {
                  if (value !== this.inputContent) {
                    this.inputContent = value;
                  }
                }),
              // Place the icon at the end.
              icon: $r('sys.symbol.xmark'),
              // Set the event and style of the icon.
              iconSymbolModifier: new SymbolGlyphModifier()
                .onClick(() => {
                  this.inputContent = '';
                })
                .fontSize(32)
            },
            // When InputType is set to SELECT_DISTRICT, the callback must be onSelectDistrict.
            controller: new functionalInputComponentManager.FunctionalInputController().onSelectDistrict((err,
              data: functionalInputComponentManager.DistrictSelectResult) => {
              if (err) {
                // Error processing.
                hilog.error(0x0000, 'testTag', 'Failed to select district, error: %{public}d %{public}s', err.code, err.message);
                return;
              }
              // Success processing.
              hilog.info(0x0000, 'testTag', 'succeeded in selecting district');
              // Display the selected region information in the input component.
              this.inputContent = data.inputContent;
            })
          })
            .layoutWeight(1)
        }.height('100%')
      }.width('100%')
    }
  }
  ```
  **Note:**
  - Set **inputType** to **functionalInputComponentManager.InputType.SELECT_DISTRICT** to specify the purpose of the input component as a province/city/district selector.
  - Set **controller** to **new functionalInputComponentManager.FunctionalInputController().onSelectDistrict**.
  - You can process the returned result and fill it back to the input component by yourself.
  - The input component supports two types of icons: symbol and image. If the icon is of the symbol type, call [iconSymbolModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalinputcomponentmanager#functionalinputparams) to set the icon event and style. If the icon is of the image type, call [iconImgModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalinputcomponentmanager#functionalinputparams) to set the icon event and style.
  - The functionalInput component supports [SmartFill](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-introduction-to-smart-fill), in which case, [ContentType](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-intelligentfilling-appendix) is set to **ADDRESS_CITY_AND_STATE**.
  For details about other parameters, please refer to [FunctionalInput (Input Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalinput).
