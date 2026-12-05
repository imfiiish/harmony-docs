---
title: "CashierComponent (Embedded IAP Cashier Component)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-cashier-component
fileName: iap-cashier-component
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > ArkTS Components"
updated: "2026-12-02 11:54:53"
---
# CashierComponent (Embedded IAP Cashier Component)

**CashierComponent** is an ArkUI embedded cashier component provided by IAP Kit. It must be used together with **cashierComponentManager** to directly display product selection and payment pages within an app, without the need to redirect to an external cashier. Currently, this component applies only to the QR code payment scenario of TVs. You can set display parameters through **CashierDisplayOptions** and process the purchase result through the **CashierListener** callback.

You can use this component to implement the following features:

- Display the payment page within an app to complete the entire process of product purchase and payment.
- Configure cashier display parameters and UI style (such as the background color).
- Listen for the purchase result and process the transaction closure to obtain a success or failure event notification.

**Since:** 6.1.0(23)

#### Modules to Import

```
import { CashierComponent, cashierComponentManager } from '@kit.IAPKit';
```

#### CashierComponent

This class is used to display the UI component of the embedded IAP cashier.

**Model restriction:** This API can be used only in the stage model.

**Decorator:** @Component

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability**: SystemCapability.Payment.IAP.EmbeddedCashier

**Since:** 6.1.0(23)

**Parameters:**

| Name | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| params | [iap.PurchaseParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#purchaseparameter) | Yes | @Require @Prop | **CashierComponent** parameter. **NOTE** This parameter must be a local variable decorated with **@State**. |
| displayOptions | [cashierComponentManager.CashierDisplayOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-cashier-component-manager#cashierdisplayoptions) | No | - | Configuration parameters of **CashierComponent**. |
| purchaseListener | [cashierComponentManager.CashierListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-cashier-component-manager#cashierlistener) | Yes | - | Used by **CashierComponent** to receive success and failure callback events. |

#### build

build(): void

Constructor for creating a [CashierComponent](#cashiercomponent) object.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability**: SystemCapability.Payment.IAP.EmbeddedCashier

**Since:** 6.1.0(23)

**Example:**

```
import { CashierComponent, cashierComponentManager,iap } from '@kit.IAPKit';
import { BusinessError} from '@kit.BasicServicesKit';

const displayOptions: cashierComponentManager.CashierDisplayOptions = {
  backgroundColor: Color.Grey
}
class PurchaseListener implements cashierComponentManager.CashierListener {
  onPurchaseSuccess: (productId: string, purchaseResult: iap.CreatePurchaseResult) => void;
  onPurchaseFailure: (productId: string, error: BusinessError<void>) => void;

  constructor() {
    this.onPurchaseSuccess = () => {

    };
    this.onPurchaseFailure = () => {

    }
  }
}
const purchaseListener = new PurchaseListener();

@Entry
@Component
struct CashierComponentPage {
  @State params: iap.PurchaseParameter = {
    // Use the product ID set by you when configuring product information as the value of productId.
    productId: 'testProduct01',
    // iap.ProductType.CONSUMABLE: consumable
    // iap.ProductType.NONCONSUMABLE: non-consumable
    // iap.ProductType.AUTORENEWABLE: auto-renewable subscription
    // iap.ProductType.NONRENEWABLE: non-renewable subscription
    productType: iap.ProductType.CONSUMABLE,
    developerPayload: 'test developer payload string.'
  };

  build() {
    Column() {
      CashierComponent({
        params: this.params,
        purchaseListener: purchaseListener,
        displayOptions: displayOptions
      });
    }
    .width(360)
    .height(640)
  }
}
```
