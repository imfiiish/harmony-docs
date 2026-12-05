---
title: "cashierComponentManager (Embedded IAP Cashier Component Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-cashier-component-manager
fileName: iap-cashier-component-manager
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > ArkTS Components"
updated: "2026-12-02 11:54:56"
---
# cashierComponentManager (Embedded IAP Cashier Component Management)

This module provides logical management for the embedded IAP cashier component, enabling apps to implement in-app payment functionality through the integration of this component.

**Since:** 6.1.0(23)

#### Modules to Import

```
import { cashierComponentManager } from '@kit.IAPKit';
```

#### CashierListener

Provides a listener for the [CashierComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-cashier-component#cashiercomponent) to handle callbacks for success and failure events resulting from component invocations.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability**: SystemCapability.Payment.IAP.EmbeddedCashier

**Since:** 6.1.0(23)

#### onPurchaseSuccess

onPurchaseSuccess(productId: string, purchaseResult: iap.CreatePurchaseResult): void

Payment success callback of the embedded IAP cashier component. Upon a successful payment via the embedded IAP cashier component, the app receives this callback to facilitate subsequent logic processing, operational event logging, and other related scenarios.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability**: SystemCapability.Payment.IAP.EmbeddedCashier

**Since:** 6.1.0(23)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| productId | string | Yes | ID of the product that is successfully purchased. |
| purchaseResult | [iap.CreatePurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#createpurchaseresult) | Yes | [iap.CreatePurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#createpurchaseresult) object obtained from the payment success callback. |

#### onPurchaseFailure

onPurchaseFailure(productId: string, error: BusinessError<void>): void

Payment failure callback of the embedded IAP cashier component. Upon a failed payment via the embedded IAP cashier component, the app receives this callback to facilitate subsequent logic processing, operational event logging, and other related scenarios.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability**: SystemCapability.Payment.IAP.EmbeddedCashier

**Since:** 6.1.0(23)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| productId | string | Yes | ID of the product that fails to be purchased. |
| error | [BusinessError<void>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#businesserror) | Yes | Error information returned by the payment failure callback. You can use this parameter to obtain the specific error cause. |

#### CashierDisplayOptions

Attributes of the cashier component.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability**: SystemCapability.Payment.IAP.EmbeddedCashier

**Since:** 6.1.0(23)

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| backgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Background color of the cashier component. |
