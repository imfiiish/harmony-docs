---
title: "Issuing an Invoice"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-invoicing
fileName: iap-invoicing
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > After-sales"
updated: "2026-12-02 11:48:41"
---
# Issuing an Invoice

#### Applying for an Invoice by a User

Starting from version 6.1.0(23), the invoice issuing function is supported. Users who have purchased a digital product can select the relevant order and follow the on-screen instructions to submit their application for an invoice.

They can perform the following steps:

1. Choose **Settings** > **HUAWEI ID** > **Payment & purchases** > **Invoice center** > **Issue invoice**, and touch **Next** next to the order for which you want to issue an invoice.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/r7-u0isGQgGcqCjeEbqnQA/en-us_image_0000002828550315.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E4FE0C0303DF4CF8D9842CFFC86874286198B4AE3B09883F84AF9D3343C0537)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/fpYwRpLyQ4-R5QVaYdU_FQ/en-us_image_0000002828670245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E49D13F266E88BACD9994FF5B0CCCE2C5BBA60FA06FB81B0C243E94D6B02EBD)
2. On the **Issue invoice** screen, select the invoice type and header type, enter the invoice headers, tax ID, and email address, and submit the invoice application.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/Yh5X1XRiS3Gnalonw9y0Gw/en-us_image_0000002800270354.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A99A4CC3A811A5DC5D2D3D36336FB9DCB90B65B46708E0AD699EF2ED67E6F41)
  After submitting the invoice application, the user returns to the **Invoice center** screen and views the invoice status of all orders in the **My invoices** area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/uI6foklRT8m_twFNg87luw/en-us_image_0000002800110422.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=46B0298768A07636F8D69B5445D0BB7A33F3B87E354CA9A2C0F2A52D635BB5FE)

#### Integrating the Invoice Issuing Entrance in Apps

**Opening the invoice issuing screen**

After a user initiates an invoice application, the app client sends a [showManagedInvoices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapshowmanagedinvoices) request to IAP Kit to open the invoice issuing screen. The request must contain the order ID (**purchaseOrderId**) for which the invoice is to be issued.

**Sample code**

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
// ...
  /**
   * Open the invoice issuing screen.
   */
  async showManagedInvoices() {
    if (!this.purchaseOrderId) {
      Logger.error(TAG, `Failed to show invoice page. Error params`);
      return;
    }
    const context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    await iap.showManagedInvoices(context, this.purchaseOrderId).then(() => {
      // The request succeeded.
      Logger.info(TAG, 'Succeeded in showing invoice page.');
      // ...
    }).catch((err: BusinessError) => {
      // The request failed.
      Logger.error(TAG, `Failed to show invoice page. Code is ${err.code}, message is ${err.message}`);
      // ...
    });
  }
```
