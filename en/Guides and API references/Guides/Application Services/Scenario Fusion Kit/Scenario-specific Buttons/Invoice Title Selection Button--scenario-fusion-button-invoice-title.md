---
title: "Invoice Title Selection Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-invoice-title
fileName: scenario-fusion-button-invoice-title
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-specific Buttons"
updated: "2026-12-02 11:49:14"
---
# Invoice Title Selection Button

#### Use Cases

You can call the invoice title selection button component to show the page for users to select from saved invoice titles.

Run the sample code and tap **Select invoice title**. Saved invoice titles are displayed for you to select. You can also tap **Manage/Add invoice header** to access the page for adding an enterprise/individual invoice title. For details, please refer to [Obtaining the Invoice Title](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-select-invoice-title).

#### Prerequisites

For app development, please refer to [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-select-invoice-title#prerequisites).

For atomic service development, please refer to [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-select-invoice-title#prerequisites).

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
              // OpenType.CHOOSE_INVOICE_TITLE indicates that the button is used to select an invoice title.
              openType: functionalButtonComponentManager.OpenType.CHOOSE_INVOICE_TITLE,
              label: 'Select invoice title',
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
            // When OpenType is set to CHOOSE_INVOICE_TITLE, the callback must be onChooseInvoiceTitle.
            controller: new functionalButtonComponentManager.FunctionalButtonController()
              .onChooseInvoiceTitle((err, data) => {
                if (err) {
                  // Error processing.
                  hilog.error(0x0000, 'testTag', 'Failed to obtain invoice title, error: %{public}d %{public}s', err.code, err.message);
                  return;
                }
                // Success processing.
                hilog.info(0x0000, 'testTag', 'succeeded in obtaining invoice title');
                // Obtain invoice information.
                let type: string = data.type;
                let title: string = data.title;
                let taxNumber: string = data.taxNumber;
                let companyAddress: string | undefined = data.companyAddress;
                let telephone: string | undefined = data.telephone;
                let bankName: string | undefined = data.bankName;
                let bankAccount: string | undefined = data.bankAccount;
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
  - Set **openType** to **functionalButtonComponentManager.OpenType.CHOOSE_INVOICE_TITLE** to specify the purpose of the button as to select an invoice title.
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onChooseInvoiceTitle**.
  - You can use the custom **Modifier** to set the button style. For details, please refer to the [example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#example-1-using-a-custom-modifier-to-set-the-style-for-a-scenario-specific-button).
  For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
