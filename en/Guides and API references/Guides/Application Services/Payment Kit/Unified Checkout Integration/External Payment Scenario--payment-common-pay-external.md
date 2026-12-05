---
title: "External Payment Scenario"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-common-pay-external
fileName: payment-common-pay-external
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Unified Checkout Integration"
updated: "2026-12-02 11:48:53"
---
# External Payment Scenario

#### Use Cases

Since version 5.0.2(14), unified checkout supports external payment.

After a user selects a product in your app/atomic service and places an order, the app/atomic service launches the unified checkout screen, on which the user can only select a third-party payment mode to complete the order payment.

Supported merchant model: Huawei Pay merchant registration is not involved.

The following figure shows the unified checkout screen for external payment.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/3BYDPiWDQiC0cmsuDSfSog/en-us_image_0000002800110564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=32A6B914734A7A6F6E0DD1B0E8F016E20C2C1D9EFEA773198BC1079D3F02029E)

#### Integration Process

The table below describes how to implement external payment via unified checkout.

| Step | Description |
| --- | --- |
| (Optional) Merchant registration | **(Optional) Register a third-party payment merchant.** The third-party payment will be completed directly on the third-party payment platform. Therefore, you may need to register or create a merchant on this platform. (You are advised to use a new merchant account for distinguishing from existing ones.) |
| [Enable the product and configure the payment modes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-common-pay-introduction#product-enabling-and-configuration) | Request to enable third-party payment and configure related payment modes. |
| Integrate unified checkout | Integrate unified checkout according to the [development procedure](#development-procedure) for external payment. |

#### Service Process

In the external payment mode, the checkout supports only third-party platform payment, and users cannot use Huawei Pay. The integration process is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/vOCZdTZOQYKhS9ri5YxurQ/en-us_image_0000002828550459.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=F16C0323ED063BDA993319461409D0D0BC8A2F5F9E0C70B84D576F53C0BC844A)

1. The merchant app constructs the [PaymentInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#paymentinfo) parameter based on the payment modes enabled by the merchant, and calls the [cashierPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#cashierpicker) API to launch the unified checkout screen of Payment Kit.
2. The unified checkout screen of Payment Kit displays available third-party payment methods. The user selects a third-party payment method and confirms the payment.
3. After the user selects a payment method and confirms the payment on the unified checkout screen, the Payment Kit client returns the payment information [PickerResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#pickerresult) to the merchant client.

**Launching the checkout screen based on URL redirection:**

1. The merchant client notifies the merchant server of the payment method.
2. The merchant server calls the third-party payment API to obtain the payment information.
3. The third-party payment server returns the payment redirection URL to the merchant server.
4. The merchant server returns the payment redirection URL to the merchant client.
5. The merchant client constructs the **order payment redirection information** [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr) and calls the [requestPayment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#requestpayment) API of Payment Kit to redirect the user to the third-party payment screen.
6. The Payment Kit client launches the third-party checkout screen based on the passed payment information.
7. The third-party payment client displays the checkout screen.
8. The user completes the payment.
9. The third-party payment server processes the payment.
10. The third-party payment server synchronously returns the payment status to the third-party payment client. The third-party payment client displays the payment status and goes back to the merchant client.
11. The third-party payment server returns the payment result to the merchant server through the callback API.
12. After receiving the payment result callback request, the merchant server performs signature verification on the payment result based on the requirements of the third-party payment service.

**Launching the checkout screen based on the API:**

1. The merchant client sends the returned payment method to the merchant server.
2. The merchant server obtains the parameters for launching the third-party checkout screen, and constructs and returns [payInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#payinfo) (the parameters for launching the checkout screen vary with the third-party payment method).
3. The merchant server returns the third-party payment information [payInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#payinfo) to the merchant client.
4. The merchant client uses [payInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#payinfo) to call the [ThirdPayClient.pay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-third-payment-service#pay) API of Payment Kit to start the third-party payment client. (The [ThirdPayClient.handlePayCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-third-payment-service#handlepaycallback) API can also be called to obtain the third-party payment processing result.)
5. Payment Kit launches the third-party checkout screen.
6. The third-party payment client displays the checkout screen.
7. The user completes the payment.
8. The third-party payment server processes the payment.
9. The third-party payment server synchronously returns the payment status to the third-party payment client. The third-party payment client displays the payment status and goes back to the merchant client.
10. The third-party payment client synchronizes the payment completion result to the Payment Kit client.
11. The Payment Kit client returns the payment result to the merchant client through the [ThirdPayClient.handlePayCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-third-payment-service#handlepaycallback) API.
12. The third-party payment server returns the payment result to the merchant server through the callback API.
13. After receiving the payment result callback request, the merchant server performs signature verification on the payment result based on the requirements of the third-party payment service, and returns the payment result to the client.

#### API Description

The API for launching unified checkout returns the result through a promise. For details about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice).

| API Name | Description |
| --- | --- |
| cashierPicker(context: common.UIAbilityContext, paymentInfo: PaymentInfo): Promise<PickerResult> | Launches unified checkout of Payment Kit (excluding Huawei Pay). |
| requestPayment(context: common.UIAbilityContext, orderStr: string, payload: string): Promise<PayResult> | Redirects to the third-party checkout screen. |
| pay(payInfo: string): Promise<void>; | Launches the third-party checkout screen. |
| handlePayCallback(want: Want): boolean; | Synchronizes the third-party payment result to the Huawei Pay checkout screen through a callback. |

#### Development Procedure

#### Launching the Unified Checkout Screen (On-Device Development)

The merchant client constructs the [PaymentInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#paymentinfo) parameter and calls the [cashierPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#cashierpicker) API to launch unified checkout of Payment Kit. After the user selects a payment method and confirms the payment, the Payment Kit client returns the payment information [PickerResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#pickerresult) to the merchant client.

If the API returns a response using the **.then()** method, the API request is properly responded. If the API returns a response using the **.catch()** method, the API request is not properly responded. If the request is abnormal, you can obtain the error code through **error.code**. For details about the error code, please refer to [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment). The sample code is as follows:

```
import { BusinessError } from '@kit.BasicServicesKit';
import { paymentService } from '@kit.PaymentKit';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  requestCashierPickerCallBack() {
    // Use your own payment order information (paymentInfo).
    const paymentInfo: paymentService.PaymentInfo= {
      tradeSummary: "*** transaction",
      amount: 100,
      currency: 'CNY',
      extraInfo: '{"***":"***"}'
    }
    paymentService.cashierPicker(this.context, paymentInfo)
      .then((pickerResult: paymentService.PickerResult) => {
        // The payment is successful.
        console.info('succeeded in paying, picker result: ', pickerResult);
      })
      .catch((error: BusinessError) => {
        // The payment fails.
        console.error(`failed to pay, error.code: ${error.code}, error.message: ${error.message}`);
      });
  }

  build() {
    Column() {
      Button('requestCashierPickerCallBack')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(() => {
          this.requestCashierPickerCallBack();
        })
      }
    .width('100%')
    .height('100%')
  }
}
```

#### Launching the Third-Party Checkout Screen (On-Device Development)

[Launch the third-party checkout screen](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-launch-third-party-payment-url) based on the payment method configured in [Product Enabling and Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-common-pay-introduction#product-enabling-and-configuration).
