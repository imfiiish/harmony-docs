---
title: "Based on the API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-launch-third-party-payment-sdk
fileName: payment-launch-third-party-payment-sdk
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Unified Checkout Integration > Launching the Third-Party Checkout Screen"
updated: "2026-12-02 11:49:32"
---
# Based on the API

- For details about the payment methods supported by the third-party checkout screen launched based on the API, please refer to [PayMethod](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-third-payment-service#paymethod).
- The API-based launch of the third-party checkout screen is available since version 6.0.0(20).
- To launch Alipay payment, you need to configure the server domain name ([https://developer.huawei.com/consumer/en/doc/atomic-guides/agc-help-harmonyos-server-domain#section1745215342321](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/agc-help-harmonyos-server-domain#section1745215342321)): [https://mobilegw.alipay.com](https://mobilegw.alipay.com).

1. The merchant client constructs the third-party payment information [payInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#payinfo) based on third-party payment platform requirements and the payment information [PayResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#payresult) (mixed payment scenario) or [PickerResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#pickerresult) (external payment scenario) returned by the Payment Kit API, and uses the information to call the [ThirdPayClient.pay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-third-payment-service#pay) API to launch the third-party checkout screen.
  The sample code for launching the third-party checkout screen is as follows:
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { thirdPaymentService } from '@kit.PaymentKit';
  import { common } from '@kit.AbilityKit';
  
  export let thirdPayClient: thirdPaymentService.ThirdPayClient | undefined = undefined;
  
  @Entry
  @Component
  struct Index {
    context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    thirdPaymentServicePayPromise() {
      thirdPayClient = new thirdPaymentService.ThirdPayClient(this.context, thirdPaymentService.PayMethod.WECHAT_PAY, 'appid_123456');
      // Use your own third-party payment information (payInfo).
      const payInfo = '{"xxx1":"***", "xxx2":"***", "token":"***"}';
      thirdPayClient.pay(payInfo).then(() => {
        // The payment is successful.
        console.info('succeeded in paying.');
      }).catch((error: BusinessError) => {
        // The payment fails.
        console.error(`failed to pay, error.code: ${error.code}, error.message: ${error.message}`);
      });
    }
  
    build() {
      Column() {
        Button('thirdPaymentServicePayPromise')
          .type(ButtonType.Capsule)
          .width('50%')
          .margin(20)
          .onClick(() => {
            this.thirdPaymentServicePayPromise();
          })
      }
      .width('100%')
      .height('100%')
    }
  }
  ```
2. When the third-party checkout screen is launched, you can also call the [ThirdPayClient.handlePayCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-third-payment-service#handlepaycallback) API to obtain the third-party payment processing result and complete the payment processing. (This API returns the payment result to the merchant client through a callback after the payment is complete.) The sample code is as follows:
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { UIAbility, Want } from '@kit.AbilityKit';
  // Import the third-party payment client object from the code file defined by the thirdPayClient object. The following is an example. The actual path depends on the app.
  import { thirdPayClient } from '../pages/thirdPaymentServicetest';
  
  // If a class ability has been implemented, you can directly add onNewWant.
  export default class EntryAbility extends UIAbility {
    onNewWant(want: Want): void {
      // The third-party payment client object must be the same as that for launching the third-party checkout screen.
      if (thirdPayClient) {
        hilog.info(0x0000, 'testTag', '%{public}s','clientForThirdPayment handlePayCallback');
        let handlePayCallback = thirdPayClient.handlePayCallback(want);
        hilog.info(0x0000, 'testTag', 'clientForThirdPayment handlePayCallback result: %{public}s', handlePayCallback);
      }
    }
  }
  ```
3. After receiving the third-party payment callback notification or successfully querying the order payment result, the merchant client completes the next-step service processing as required by the third-party payment platform, for example, verifying the signature of the returned payment result.
