---
title: "ecnyPaymentService (e-CNY Payment Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-ecnypaymentservice
fileName: payment-ecnypaymentservice
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > ArkTS API"
updated: "2026-12-02 11:55:02"
---
# ecnyPaymentService (e-CNY Payment Service)

This module provides the e-CNY payment service.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.1(13).

**System capability:** SystemCapability.Payment.ECNYPaymentService

**Since:** 5.0.1(13)

#### Modules to Import

```
import { ecnyPaymentService } from '@kit.PaymentKit';
```

#### EcnyOrderInfo

Defines the order information passed when the e-CNY checkout screen is launched.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.1(13).

**System capability:** SystemCapability.Payment.ECNYPaymentService

**Since:** 5.0.1(13)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| merchantAppId | string | No | No | Application ID allocated by the operation organization. |
| merchantNo | string | No | No | Merchant ID allocated by the operation organization. |
| acqAgtInstnId | string | No | Yes | Financial institution code of the service provider. This parameter is mandatory for merchants [who have joined the network through the service provider](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-digital-cny-pay-preparations). If this parameter is not set, it is left empty by default. |
| creditorInstitutionId | string | No | No | Financial institution code of the payment collection agency. |
| encryptedKey | string | No | No | Key ciphertext used to encrypt order information. |
| encryptedInfo | string | No | No | Encrypted order information. |
| encryptionSN | string | No | Yes | Serial number of the encryption certificate of the collection agency. If this parameter is not set, it is left empty by default. |
| lastWalletId | string | No | Yes | Last four digits of the payment wallet ID. If this parameter is passed, the wallet can be selected by default on the e-CNY checkout screen. If this parameter is not set, it is left empty by default. |
| extraInfo | string | No | Yes | Reserved field. The value is a JSON string. If this parameter is not set, it is left empty by default. Example: {"key1":"value1"}. |

For details about how to obtain and use related parameters, see the development guide provided by the operator or service provider (customer service hotline: 956196).

#### EcnyPayResult

Defines the e-CNY payment result.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.1(13).

**System capability:** SystemCapability.Payment.ECNYPaymentService

**Since:** 5.0.1(13)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| orderNo | string | No | No | Order number. |
| extraInfo | string | No | Yes | Reserved field. The value is a JSON string. Example: {"key1":"value1"}. |

#### requestEcnyPayment

requestEcnyPayment(context: common.Context, orderInfo: EcnyOrderInfo): Promise<EcnyPayResult>

Provides the basic payment function. Before calling this method, ensure that the network is connected. After this method is called, the e-CNY checkout screen is displayed. This method uses a promise to return the payment result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.1(13).

**System capability:** SystemCapability.Payment.ECNYPaymentService

**Device behavior differences**: This API is supported on phones. On other device types, it returns error code 1014900005.

**Since:** 5.0.1(13)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | common.[Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Yes | Context. If this parameter is not passed, error code 401 will be reported. |
| orderInfo | [EcnyOrderInfo](#ecnyorderinfo) | Yes | Order information passed when the checkout screen is launched. If this parameter is not passed, error code 401 will be reported. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[EcnyPayResult](#ecnypayresult)> | Promise used to return the payment result. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types. |
| 1014900000 | The operation was canceled by the user. |
| 1014900001 | Payment failed. |
| 1014900002 | The transaction has been processed. |
| 1014900003 | Duplicate request. |
| 1014900004 | Network connection error. |
| 1014900005 | The payment environment is not ready. |

**Example**

For details about how to obtain the **context** in the example, see [Obtaining the Context of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-usage#obtaining-the-context-of-uiability).

```
import { ecnyPaymentService } from '@kit.PaymentKit';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  requestEcnyPaymentPromise() {
    // Please use the actual order information (orderInfo).
    const orderInfo: ecnyPaymentService.EcnyOrderInfo = {
      merchantAppId: '***',
      merchantNo: '***',
      acqAgtInstnId: '***',
      creditorInstitutionId: '***',
      encryptedKey: '***',
      encryptedInfo: '***',
      encryptionSN: '***',
      extraInfo: '***',
      lastWalletId: '***'
    };
    ecnyPaymentService.requestEcnyPayment(this.context, orderInfo)
      .then((result: ecnyPaymentService.EcnyPayResult) => {
        // The payment is successful.
        console.info(`succeeded in paying, result.orderNo: ${result.orderNo}, result.extraInfo: ${result.extraInfo}`);
      });
  }

  build() {
    Column() {
      Button('requestEcnyPaymentPromise')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(() => {
          this.requestEcnyPaymentPromise();
        })
    }
    .width('100%')
    .height('100%')
  }
}
```
