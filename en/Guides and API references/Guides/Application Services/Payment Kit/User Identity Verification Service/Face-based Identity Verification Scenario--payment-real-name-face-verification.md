---
title: "Face-based Identity Verification Scenario"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-real-name-face-verification
fileName: payment-real-name-face-verification
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > User Identity Verification Service"
updated: "2026-12-02 11:48:45"
---
# Face-based Identity Verification Scenario

#### Use Cases

Since version 5.1.1(19), the face-based identity verification scenario is supported.

When you need to verify the identity of a user who is performing operations on your app or atomic service, you can integrate the face-based identity verification capability.

Supported merchant model: N/A

The following figure shows the face-based identity verification screen.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/lfG5JQLPSY2UMNg8TmTcFg/en-us_image_0000002828670393.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=30A829947B5ABDBFD6DD86BEF3FDC00301ED0FE457873B814ACF6B00041063CC)

#### Constraints

The face-based identity verification capability supports phones and tablets, and supports PCs and 2-in-1 devices since version 6.1.1(24).

To ensure the accuracy of face recognition, the face-based identity verification function must be called in full-screen mode.

#### Integration Process

The following table describes the process of integrating face-based identity verification of Huawei Pay.

| Step | Description |
| --- | --- |
| Prepare for the development | Complete the development preparations before proceeding with the integration. - [On-device app configuration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-config-app-identity-info) - [Preparation for integration of the identity verification service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-real-name-preparations) |
| Integrate face-based identity verification | Complete the integration according to the [development procedure](#development-procedure) for face-based identity verification. |

#### Service Process

By integrating the face-based identity verification capability, you can easily verify the identity of a user and confirm that the operation is performed by the user itself. The integration process is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/zsR3Is3qT1OtbSQy7jrpMw/en-us_image_0000002800270504.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=8ABB239DB7831893BA270D7059131D587FA994020C9A99DC057BADA3E04D404F)

1. Your client collects the user's real-name information, encrypts the information, and sends a request to your server to initiate face-based identity pre-verification.
2. Your server calls the [API for face-based identity pre-verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-face-verifactaion-preverify) of the Payment Kit server to obtain the pre-verification ID (**preVerifyId**).
3. The Payment Kit server decrypts the request and obtains the user's real-name information for verification.
4. After verifying the user's real-name information, the Payment Kit server returns the pre-verification ID to your server.
5. Your server returns the pre-verification information to your client.
6. Your client uses the pre-verification ID to call the [startFaceVerification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-realnameservice#startfaceverification) API to launch the face-based identity verification screen.
7. The Payment Kit client displays the verification information.
8. The user agrees and completes the face-based verification. The Payment Kit client requests the Payment Kit server to process the verification.
9. The Payment Kit server completes the face-based verification and returns the verification result to the Payment Kit client.
10. The Payment Kit client displays the verification result to the user.
11. The Payment Kit client synchronously returns the identity verification ID to your client.
12. Your client uses the identity verification ID to request your server to query the identity verification result.
13. Your server calls the [API for face-based identity verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-face-verifactaion-result) of the Payment Kit server to query the verification result.
14. The Payment Kit server returns the face-based identity verification result to your server.
15. Your server returns the face-based identity verification result to your client, and your client performs the next-step service processing based on the verification result.

#### API Description

The following table describes the API for opening the face-based identity verification screen. For details about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-realnameservice#startfaceverification).

| API Name | Description |
| --- | --- |
| startFaceVerification(context: common.UIAbilityContext \| common.UIExtensionContext, preVerifyId: string): Promise<string>; | Opens the face-based identity verification screen. |

#### Development Procedure

#### Initiating Face-based Pre-Verification (Server Development)

Call the [API for face-based identity pre-verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-face-verifactaion-preverify) to obtain the pre-verification ID and return the ID to the device to open the face-based identity verification screen. For details about the server development procedure, please refer to the server development in [Real-Name Information Verification/Authorization Scenario](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-real-name-verification#real-name-information-verification).

#### Launching Face-based Identity Verification (On-Device Development)

Your client uses the pre-verification ID returned by the backend service as a parameter to call the [startFaceVerification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-realnameservice#startfaceverification) API to launch the face-based identity verification screen. If the API returns a result using the **.then()** method, the API request is successful. If the API returns a result using the **.catch()** method, the API request fails. If the request is abnormal, you can obtain the error code through **error.code**. For details about the error code, please refer to [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment). The sample code is as follows:

```
import { BusinessError } from '@kit.BasicServicesKit';
import { realNameService } from '@kit.PaymentKit';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  requestStartFaceVerificationPromise() {
    // Use the actual pre-verification ID (preVerifyId) of the developer.
    let preVerifyId = 'Valid pre-verification ID obtained by the backend service';
    realNameService.startFaceVerification(this.context, preVerifyId)
      .then((verifyResultId: string ) => {
        // Face-based verification is successful.
        console.info(`succeeded in face verifying, verifyResultId: ${verifyResultId}`);
      })
      .catch((error: BusinessError) => {
        // Face-based verification failed.
        console.error(`failed to face verification, error.code: ${error.code}, error.message: ${error.message}`);
      });
  }

  build() {
    Column() {
      Button('requestStartFaceVerificationPromise')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(() => {
          this.requestStartFaceVerificationPromise();
        })
      }
    .width('100%')
    .height('100%')
  }
}
```

#### Querying the Face-based Identity Verification Result (Server Development)

Call the [API for face-based identity verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-face-verifactaion-result) to query the verification result.
