---
title: "FunctionalInput (Input Component)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalinput
fileName: scenario-fusion-functionalinput
lang: en
section: "Guides and API references > API references > Application Services > Scenario Fusion Kit > ArkTS Components"
updated: "2026-12-02 11:55:02"
---
# FunctionalInput (Input Component)

This module provides the FunctionalInput component for your app to quickly display a region selection page for users to select a region.

The FunctionalInput component needs to work with the [functionalInputComponentManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalinputcomponentmanager) component to implement relevant functions.

**Since:** 5.1.0(18)

#### Modules to Import

```
import { FunctionalInput, functionalInputComponentManager } from '@kit.ScenarioFusionKit';
```

#### FunctionalInput

Scenario-specific input component.

This module provides the FunctionalInput component for HarmonyOS apps and atomic services to implement functions such as province/district/city selection and modification of the text and style for an input box.

The FunctionalInput component needs to work with the [functionalInputComponentManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalinputcomponentmanager) component to implement relevant functions.

**Decorator:** @Component

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.1.0(18).

**System capability:** SystemCapability.AtomicserviceComponent.UIComponent

**Since:** 5.1.0(18)

| Name | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| params | functionalInputComponentManager.[FunctionalInputParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalinputcomponentmanager#functionalinputparams) | Yes | @Prop | FunctionalInput component parameters. |
| controller | functionalInputComponentManager.[FunctionalInputController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalinputcomponentmanager#functionalinputcontroller) | Yes | - | FunctionalInput component controller, which is used to receive click events of the component. |

#### build

build(): void

Constructor used to create a **FunctionalInput** object.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.1.0(18).

**System capability:** SystemCapability.AtomicserviceComponent.UIComponent

**Since:** 5.1.0(18)

**Example:**

```
import { FunctionalInput, functionalInputComponentManager } from '@kit.ScenarioFusionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { SymbolGlyphModifier, TextInputModifier } from '@kit.ArkUI';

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
