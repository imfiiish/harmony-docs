---
title: "e-CNY Payment Scenario"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-digital-cny-pay
fileName: payment-digital-cny-pay
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit"
updated: "2026-12-02 11:48:24"
---
# e-CNY Payment Scenario

1. The app may crash if the ROM version on the user's phone is too early. You are advised to capture and handle the exceptions thrown by open APIs.
2. The HUAWEI Wallet version must be **1.0.8.305** or later.

#### Use Cases

Since version 5.0.1(13), the e-CNY payment scenario is supported.

For example, if a user wants to top up their phone bill through a digital wallet, they can open the merchant app, select the top-up amount, and initiate the payment. The merchant can integrate the e-CNY payment service to launch the e-CNY checkout screen for the user to complete the payment.

Supported merchant model: [merchant registered by the operating organization or handling service organization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-digital-cny-pay-preparations)

The following figure shows the e-CNY checkout screen.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/5_DnsgWoTtyRtu1ZVqRQEA/en-us_image_0000002800270498.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=C38E560FB2C8D6F74EE8B45159BF2365BC4D5B2032A33A39A08D3DB8CCE29B2F)

#### Integration Process

The following table describes the process of integrating e-CNY payment.

| Step | Description |
| --- | --- |
| Prepare for the development | Complete the development preparations before proceeding with the integration. - [Preparing for e-CNY Payment Integration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-digital-cny-pay-preparations) |
| Integrate e-CNY payment | Complete the integration according to the [development procedure](#development-procedure) for e-CNY payment. |

#### Service Process

By integrating the e-CNY payment service, you can quickly implement the e-CNY payment capability in your app.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/qpf3vPTgR1WxPzOmvZwTLw/en-us_image_0000002800110562.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E7E64395E3FE8B03F10FB6448E69CF7B9CC6D9B117D7EB239DFFB27F9FD5442)

1. The merchant client requests the merchant server to create a product order.
2. The merchant server calls the order placement API provided by the operating organization or handling service organization based on the merchant mode (operating organization merchant or handling service organization merchant) to place an order on the e-CNY server. For details about the API, please refer to the [development guide provided by the operating organization or handling service organization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-27) cooperating with the merchant.
3. The e-CNY server returns the encrypted order information.
4. The merchant server constructs the order information parameter [orderInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-ecnypaymentservice#ecnyorderinfo) and returns it to the merchant client.
5. The merchant client calls the [requestEcnyPayment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-ecnypaymentservice#requestecnypayment) API to launch the e-CNY checkout screen of the Payment Kit client.
6. The Payment Kit client displays the e-CNY checkout screen.
7. The user selects the e-CNY wallet to complete the payment on the checkout screen. The Payment Kit client requests the e-CNY server to process the payment.
8. The e-CNY server successfully processes the payment order.
9. The e-CNY server returns the payment result to the Payment Kit client.
10. The Payment Kit client displays the payment result screen.
11. After the user closes the payment result screen, the Payment Kit client returns the payment status to the merchant client.
12. After the payment is processed, the e-CNY server asynchronously notifies the merchant server of the payment result.

#### API Description

The API returns the result through a promise. For details about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-ecnypaymentservice).

| API Name | Description |
| --- | --- |
| requestEcnyPayment(context:common.Context, orderInfo: EcnyOrderInfo): Promise<EcnyPayResult>; | Launches the e-CNY checkout screen. |

#### Development Procedure

#### Obtaining the Development Guide

Call the e-CNY customer service hotline (956196) to obtain the development guide provided by the operating organization or handling service organization.

#### Pre-ordering (Server Development)

Perform development based on the development guide provided by the operating organization or handling service organization.

#### Launching the e-CNY Checkout Screen (On-Device Development)

The merchant client uses [orderInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-ecnypaymentservice#ecnyorderinfo) as a parameter to call the [requestEcnyPayment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-ecnypaymentservice#requestecnypayment) API to launch the e-CNY checkout screen.

If the API returns a result using the **.then()** method, the order payment is successful. If the API returns a result using the **.catch()** method, the order payment fails.

If the request is abnormal, you can obtain the error code through **error.code**. For details about the error code, please refer to [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment).

The sample code is as follows:

```
import { BusinessError } from '@kit.BasicServicesKit';
import { ecnyPaymentService } from '@kit.PaymentKit';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  requestEcnyPaymentPromise() {
    // Use your own order information (orderInfo).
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
      })

      .catch((error: BusinessError) => {
        // The payment fails.
        console.error(`failed to pay, error.code: ${error.code}, error.message: ${error.message}`);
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

- If you use e-CNY checkout for the first time, the system automatically starts the e-CNY atomic service to complete the authorization and sign-in.
- The payment is successful. It is not recommended to use the result returned by the client as the user's payment result. Instead, use the result notification received by the server or the result returned by the query API.

#### Payment Result Callback Notification (Server Development)

Perform development based on the development guide provided by the operating organization or handling service organization.
