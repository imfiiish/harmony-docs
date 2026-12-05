---
title: "Obtaining the Invoice Title"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-select-invoice-title
fileName: account-select-invoice-title
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Access to User Information of a HUAWEI ID"
updated: "2026-12-02 11:49:12"
---
# Obtaining the Invoice Title

#### Use Cases

When an app needs to obtain a user's invoice title, it can use the invoice assistant capability provided by Account Kit to help the user access the invoice title selection screen to select or manage invoice titles. This section describes the function of obtaining an invoice title provided by Account Kit. Additionally, the [invoice title selection button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-invoice-title) provided by Scenario Fusion Kit can be used to obtain an invoice title.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/FZJyZtNCRSOCqtXyRQiB8A/en-us_image_0000002828550165.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D73FAC346B96CEE23736F424BCA28FA75C78E52E8446EF0B7AFEB010D5FC91A3)

#### Constraints

The capability of obtaining an invoice title is not supported on wearables and TVs.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/fxve_sW7SlW61ORUGPZtAQ/en-us_image_0000002828670095.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4AFD62BFB48D4E01163BF601B1E21DC4A15DE97984352FDB9F499F812AB8581)

The process is as follows:

1. When the user needs to use an invoice title, the app calls the API for selecting an invoice title to show the screen where the user can select an invoice title.
2. Then, the user can select an existing invoice title on this screen or redirect to the invoice title management screen to add a new one. The invoice title finally confirmed by the user will be returned to the app.

#### API Description

The table below lists the key API for obtaining the invoice title of a user. For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-invoiceassistant).

| API | Description |
| --- | --- |
| [selectInvoiceTitle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-invoiceassistant#selectinvoicetitle)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<[InvoiceTitle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-invoiceassistant#invoicetitle)> | Shows the invoice title selection screen and returns the selected invoice title asynchronously through a promise. |

The above APIs must be called within the lifecycle of a page or custom component.

#### Prerequisites

Before coding, make sure that you have [configured the signing information and fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id). No additional scope or permission needs to be requested for the scenario described in this topic.

#### Development Procedure

1. Import the [invoiceAssistant](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-invoiceassistant) module and related common modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { invoiceAssistant } from '@kit.AccountKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the [selectInvoiceTitle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-invoiceassistant#selectinvoicetitle) method to show the invoice title selection screen.
  ```
  try {
    if (canIUse('SystemCapability.HuaweiID.InvoiceAssistant')) {
      invoiceAssistant.selectInvoiceTitle(context).then((data: invoiceAssistant.InvoiceTitle) => {
        // ...
      }).catch((error: BusinessError) => {
        hilog.error(domainId, logTag,
          `Failed to selectInvoiceTitle. BusinessError errCode: ${error.code}, errMessage: ${error.message}`);
      });
    } else {
      hilog.error(domainId, logTag, 'The API is not supported on this device.');
    }
  } catch (error) {
    hilog.error(domainId, logTag,
      `Failed to selectInvoiceTitle. errCode: ${error.code}, errMessage: ${error.message}`);
  }
  ```
