---
title: "FunctionalButton (Button Component)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton
fileName: scenario-fusion-functionalbutton
lang: en
section: "Guides and API references > API references > Application Services > Scenario Fusion Kit > ArkTS Components"
updated: "2026-12-02 11:54:55"
---
# FunctionalButton (Button Component)

This module provides the FunctionalButton component that can help you develop scenario-specific capabilities, including mobile number quick verification, real-time mobile number verification, avatar selection, authorization setting page display, app launch, shipping address selection, invoice title selection, map location selection, real-name information verification, identity verification by face, live view subscription, permission settings, service updates authorization code retrieval, atomic service sharing, feedback, and mobile number and risk level retrieval.

The FunctionalButton component must work with the [functionalButtonComponentManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager) component to implement relevant functions.

**Since:** 4.1.0(11)

#### Modules to Import

```
import { FunctionalButton, functionalButtonComponentManager } from '@kit.ScenarioFusionKit';
```

#### FunctionalButton

Scenario-specific button component.

This module provides the scenario-specific button component FunctionalButton for HarmonyOS apps and atomic services to integrate for implementing relevant functions.

The button component needs to work with the [functionalButtonComponentManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager) component to implement relevant functions.

**Decorator:** @Component

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 4.1.0(11).

**System capability:** SystemCapability.AtomicserviceComponent.UIComponent

**Since:** 4.1.0(11)

| Name | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| params | functionalButtonComponentManager.[FunctionalButtonParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#functionalbuttonparams) | Yes | @Prop | FunctionalButton component parameters. |
| controller | functionalButtonComponentManager.[FunctionalButtonController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#functionalbuttoncontroller) | Yes | - | FunctionalButton component controller, which is used to receive click events of the component. |

#### build

build(): void

A constructor used to create a **FunctionalButton** object.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 4.1.0(11).

**System capability:** SystemCapability.AtomicserviceComponent.UIComponent

**Since:** 4.1.0(11)

**Example:**

```
import { FunctionalButton, functionalButtonComponentManager } from '@kit.ScenarioFusionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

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
              bgColor:functionalButtonComponentManager.ColorType.DEFAULT,
              size: functionalButtonComponentManager.SizeType.DEFAULT,
              plain: false,
              disabled:false,
              loading: false,
              hoverClass: functionalButtonComponentManager.HoverClassType.HOVER_CLASS,
              hoverStartTime: 0,
              hoverStayTime: 0,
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
              // Obtain an authorization code.
              let authorizationCode = data.code;
            })
        })
      }.width('100%')
    }.height('100%')
  }
}
```
