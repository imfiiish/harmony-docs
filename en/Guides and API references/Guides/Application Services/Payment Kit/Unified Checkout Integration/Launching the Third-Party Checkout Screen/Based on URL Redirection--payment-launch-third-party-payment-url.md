---
title: "Based on URL Redirection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-launch-third-party-payment-url
fileName: payment-launch-third-party-payment-url
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Unified Checkout Integration > Launching the Third-Party Checkout Screen"
updated: "2026-12-02 11:49:26"
---
# Based on URL Redirection

1. The merchant client creates an order based on the third-party payment platform requirements and the payment information [PayResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#payresult) (mixed payment scenario) or [PickerResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#pickerresult) (external payment scenario) returned by the Payment Kit API, obtains the URL for launching the third-party checkout screen, and constructs the order payment redirection information [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr). Then, the client calls the [requestPayment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#requestpayment) API for redirection or launching the third-party checkout screen.
  The sample code for redirection to the third-party checkout screen is as follows:
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { paymentService } from '@kit.PaymentKit';
  import { common } from '@kit.AbilityKit';
  
  @Entry
  @Component
  struct Index {
   context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
   requestPaymentPromise() {
     // Use your order information (orderStr) to redirect to the third-party payment screen.
     const orderStr = '{"nextAction":"L","linkUrl":"","scheme":"","clientToken":"***"}';
     paymentService.requestPayment(this.context, orderStr, 'AP')
       .then(() => {
         console.info('requestPayment success');
       })
       .catch((error: BusinessError) => {
         // The payment fails.
         console.error(`requestPayment failed, error.code: ${error.code}, error.message: ${error.message}`);
       });
   }
  
   build() {
     Column() {
       Button('requestPaymentPromise')
         .type(ButtonType.Capsule)
         .width('50%')
         .margin(20)
         .onClick(() => {
           this.requestPaymentPromise();
         })
       }
     .width('100%')
     .height('100%')
   }
  }
  ```
2. You complete the next-step service processing as required by the third-party payment platform after the order payment is complete, for example, verifying the signature of the returned payment result.
