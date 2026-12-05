---
title: "Contracted Auto-Debit Scenario"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-withhold-process
fileName: payment-withhold-process
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > PIN-free Payment Integration"
updated: "2026-12-02 11:48:53"
---
# Contracted Auto-Debit Scenario

#### Use Cases

Since version 4.1.0(11), the contracted auto-debit scenario is supported.

After a user becomes a member of a merchant app or atomic service for a period of time, the user wants to enable auto-renewal for each month without having to manually renew the membership each month. The merchant can provide an auto-renewal option for the user to enable the function. The merchant initiates a contract signing request through the contract pre-signing API. After the signed contract takes effect, the merchant can directly initiate a PIN-free payment request based on the time specified in the contract to complete the payment and renewal when the membership expires. The user does not need to manually renew the membership each month.

Supported merchant models: direct merchant, platform merchant, and service provider

Huawei Pay agreement screen:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/m9ZPULKAQ5WiQS_PDa0TqQ/en-us_image_0000002828550455.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAE864A3C90652DD28BD700EDCF74388EBDBBC006A89CFEE7A20898DD08D4D00)

#### Service Process

By integrating the contracted auto-debit capability of Payment Kit, you can initiate a payment request to deduct fee from a user's Huawei Pay account after obtaining the contracted authorization of the user. The user does not need to enter the payment password, and the payment method specified in the contract can be used to complete the deduction. The integration process is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/Fk-7TshZQeGgS95FgwrChQ/en-us_image_0000002828670387.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=F05AB72326D8F0354B49F74B2558D5C51A9B7A70CF8C46AE8FD9D15C3609C50E)

1. The merchant client requests the merchant server to create a contract signing order.
2. The merchant server calls the [pre-signing API for merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-presign) or [pre-signing API for service providers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-withhold-presign) of the Payment Kit server based on the merchant model.
3. The Payment Kit server returns the pre-signing ID (preSignNo) to the merchant server.
4. The merchant server constructs the [contractStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#contractstr) parameter and returns it to the merchant client.
5. The merchant client uses **contractStr** to call the [requestContract](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#requestcontract) API to launch the contract signing screen of Payment Kit.
6. The Payment Kit client displays the contract signing information on the contract signing screen.
7. The user completes the contract signing operation on the contract signing screen of the Payment Kit client.
8. The Payment Kit server processes the contract signing.
9. After the contract signing is successful, the Payment Kit server returns the contract signing result to the Payment Kit client.
10. The Payment Kit client displays the contract signing result screen.
11. After the user closes the contract signing result screen, the Payment Kit client returns to the merchant client.
12. After the contract signing is complete, the Payment Kit server calls the callback API passed when the merchant server calls the pre-signing API to return the contract signing result to the merchant server.
13. After receiving the contract signing result callback response, the merchant server performs [SM2-based signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signature-verification-rules) on the contract signing result.
14. After the contract signing is complete, the merchant server can call the [API for direct merchants to apply for PIN-free payment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-apply) or [API for service providers to apply for PIN-free payment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-withhold-apply) of the Payment Kit server to complete fee deduction.
15. After the merchant server calls the Payment Kit server API for applying for PIN-free payment, the Payment Kit server synchronously returns the PIN-free payment application result.
16. After the Payment Kit server successfully processes the PIN-free payment, it calls the callback API passed when the merchant server calls the PIN-free payment API to return the fee deduction result to the merchant server.
17. After receiving the fee deduction result callback response, the merchant server performs [SM2-based signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signature-verification-rules) on the fee deduction result.

#### API Description

APIs use either a promise or AsyncCallback to return the result. The APIs that use a promise provide the same functions as their counterparts that use an AsyncCallback. For details about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice).

| API Name | Description |
| --- | --- |
| requestContract(context: common.UIAbilityContext, contractStr: string): Promise<void>; | Launches the contract signing screen of Payment Kit. |
| requestContract(context: common.UIAbilityContext, contractStr: string, callback: AsyncCallback<void>): void; | Launches the contract signing screen of Payment Kit. |

#### Development Procedure

#### Pre-signing (Server Development)

1. Call the [pre-signing API for direct merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-presign) or [pre-signing API for service providers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-withhold-presign) based on the merchant model to obtain **preSignNo** and construct the contract signing information parameter [contractStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#contractstr).
  To ensure the security and reliability of payment orders, the input parameters in the request body and the **PayMercAuth** object in the request header need to be sorted and concatenated for signing. For details, please refer to [Signing Rules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signing-rules).
  The following is a snippet of the [sample code](https://gitcode.com/HarmonyOS_Samples/paymentkit-sample-code-serverdemo-java) for sending an open API request and constructing the [contractStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#contractstr) parameter:
  ```
  import com.huawei.petalpay.paymentservice.apiservice.client.model.BaseGwRspWithSign;
  import com.huawei.petalpay.paymentservice.apiservice.client.model.PreSignRequestV2;
  import com.huawei.petalpay.paymentservice.apiservice.client.model.PreSignResponse;
  import com.huawei.petalpay.paymentservice.core.client.DefaultPetalPayClient;
  import com.huawei.petalpay.paymentservice.core.client.PetalPayClient;
  import com.huawei.petalpay.paymentservice.example.common.CommonResponse;
  import com.huawei.petalpay.paymentservice.example.common.MercConfigUtil;
  
  public class MercApiController {
      private static PetalPayClient payClient = new DefaultPetalPayClient(MercConfigUtil.getMercConfig());
      /**
       * Call the pre-signing API.
       */
      public CommonResponse contractPreSignAppV2() {
          // Assemble the object.
          PreSignRequestV2 preSignReq = getPreSignRequestV2();
          PreSignResponse response = null;
          try {
              response = payClient.execute("POST", "/api/v2/contract/presign/app", PreSignResponse.class, preSignReq);
          } catch (Exception e) {
              // Handle exceptions.
              log.error("request error ", e);
              return CommonResponse.buildErrorRsp(e.getMessage());
          }
          if (!validResponse(response)) {
              // Handle exceptions.
              log.error("response is invalid ", response);
              return CommonResponse.buildFailRsp(response);
          }
          return CommonResponse.buildSuccessRsp(payClient.buildContractStr(response.getPreSignNo()));
      }
      public static boolean validResponse(BaseGwRspWithSign rsp) {
          return rsp != null && "000000".equals(rsp.getResultCode());
      }
      /**
       * Assemble the pre-signing API request parameters. The merchant needs to implement the function as needed.
       */
      private PreSignRequestV2 getPreSignRequestV2() {
          return PreSignRequestV2.builder().appId(MercConfigUtil.APP_ID) // Set the app ID to the one bound to the merchant.
              .mercContractCode("pay-example-" + System.currentTimeMillis()) // Contract code, which changes for each request. Replace pay-example- with the order prefix of the merchant.
              .mercNo(MercConfigUtil.MERC_NO) // Merchant ID.
              .planId("100") // Contract template ID, which is generated by Huawei Pay when the merchant submits a permission application for entrusted payment to Huawei Pay. Enter a correct contract template ID.
              .callbackUrl("https://www.xxxxxx.com/hw/sign/callback") // Callback notification URL, which must be an HTTPS URL that can be directly accessed. The value can contain a maximum of 512 characters. Replace it with the correct result notification callback URL.
              .build();
      }
  }
  ```

#### Launching the Contract Signing Screen of Huawei Pay (On-Device Development)

The merchant client uses [contractStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#contractstr) as a parameter to call the [requestContract](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#requestcontract) API to launch the contract signing screen of Payment Kit.

If the API returns a result using the **.then()** method, the order payment is successful. If the API returns a result using the **.catch()** method, the order payment fails. If the request is abnormal, you can obtain the error code through **error.code**. For details about the error code, please refer to [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment). The sample code is as follows:

```
import { BusinessError } from '@kit.BasicServicesKit';
import { paymentService } from '@kit.PaymentKit';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  requestContractPromise() {
    // Please use the actual input parameter information (**contractStr**).
    const contractStr = '{"appId":"***","preSignNo":"***"}';
    paymentService.requestContract(this.context, contractStr)
      .then(() => {
        // The contract signing is successful.
        console.info('succeeded in signing');
      })
      .catch((error: BusinessError) => {
        // The contract signing fails.
        console.error(`failed to sign, error.code: ${error.code}, error.message: ${error.message}`);
      });
  }

  build() {
    Column() {
      Button('requestContractPromise')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(() => {
          this.requestContractPromise();
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

- If a user has not signed in, the system will automatically launch the HUAWEI ID sign-in screen, asking the user to sign in first. If the user cancels the sign-in or the sign-in fails, the contract signing process will be interrupted.
- The contract signing is successful. It is not recommended to use the result returned by the client as the user's contract signing result. Instead, use the result notification received by the server or the result returned by the query API.

#### Contract Signing Result Callback Notification (Server Development)

After the payment is successful, the Huawei Pay server calls the callback API provided by you to send the contract signing information to your server. For details about the callback information, please refer to the [contract signing result callback notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-sign-notify).

The callback API is the callback URL specified by the input parameter **callbackUrl** when you call the pre-signing API or the callback URL configured in the signing template.

To ensure the validity of the information, the merchant server needs to perform [SM2-based signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signature-verification-rules) on the returned contract signing information. Pay attention to the following during signature verification:

1. Use the complete content of the notification for signature verification.
2. Before signature verification, sort and combine the returned data. The **sign** field indicates the signature value. The content to be verified must exclude the **sign** field.
3. Use the [Huawei Pay certificate](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-certificates-config#huawei-pay-certificate) as the public key for signature verification.

#### Extension

After implementing the preceding capabilities, you can also call the following APIs to perform order-related operations.

#### Direct Merchant

[Apply for PIN-free payment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-apply), [query a contract signing order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-query-contractcode), [query an entrusted payment order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-query-merc-order), [apply for contract termination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-unsign), [apply for a refund](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-refunds), [query a refund order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-query-merc-refund-order), [query a reconciliation statement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-query-trade-bill), and [query a settlement bill](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-query-settle-bill).

#### Service Provider

[Apply for PIN-free payment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-withhold-apply), [query a contract signing order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-withhold-query-contractcode), [query an entrusted payment order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-withhold-query-merc-order), [apply for contract termination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-withhold-unsign), [apply for a refund](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-withhold-refunds), [query a refund order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-withhold-query-merc-refund-order), [query a reconciliation statement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-agent-query-trade-bill), and [query a settlement bill](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-agent-query-settle-bill).
