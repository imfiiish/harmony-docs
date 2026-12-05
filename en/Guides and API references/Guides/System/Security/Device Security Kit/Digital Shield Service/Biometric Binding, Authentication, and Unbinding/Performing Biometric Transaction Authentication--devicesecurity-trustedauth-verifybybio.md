---
title: "Performing Biometric Transaction Authentication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-trustedauth-verifybybio
fileName: devicesecurity-trustedauth-verifybybio
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Digital Shield Service > Biometric Binding, Authentication, and Unbinding"
updated: "2026-12-02 11:53:25"
---
# Performing Biometric Transaction Authentication

#### Use Cases

After enabling biometric authentication, a user can complete transaction authentication using the bound biometric features (face or fingerprint).

#### Constraints

1. In versions earlier than 6.1.1(24), this function is supported only on mobile phones. In 6.1.1(24) and later versions, this function is supported on PCs/2-in-1 devices and tablets with the TUI capability. You can call the checkConfirmUITextFormat API to check whether a device has the TUI capability. When an unsupported device calls the service APIs of the Digital Shield service, error code 1019100016 is returned.
2. Currently, only one fingerprint or face can be bound for payment authentication.
3. This function requires the app server of an enterprise developer to complete API access to support the device-cloud collaborative authentication process.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/msUP-8LbTXCUqq5IR01L0g/en-us_image_0000002828669637.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=A79DC9A979008CE8703C30E11C465FB801D2515E746B71678C8969EB7166FE72)

#### API Description

For details about the APIs and their usage, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-trusted-auth).

| API | Description |
| --- | --- |
| [procContentAuthentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationproccontentauthentication)(challenge: Uint8Array, authID: bigint, authMsg: AuthReqParams, label: TUILable): Promise<AuthToken> | Processes transaction information. |
| [getBiometricAuthToken](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationgetbiometricauthtoken)(operType: OperateType, tuiAuthToken: Uint8Array, bioAuthToken: Uint8Array): Promise<AuthToken> | Obtains the **authToken** corresponding to biometric transaction authentication. |

#### BioAuthn Transaction UI

The figure shows an example of the UI for facial verification for transaction authentication. After a user confirms the transaction information, the facial verification screen is displayed to complete the BioAuthn transaction.

#### Development Procedure

1. Import the **huks** module, **userAuth** module, **trustedAuthentication** module, and dependent modules.
  ```
  import { resourceManager } from '@kit.LocalizationKit'
  import { huks } from '@kit.UniversalKeystoreKit';
  import { userAuth } from '@kit.UserAuthenticationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { trustedAuthentication } from '@kit.DeviceSecurityKit';
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { common } from '@kit.AbilityKit';
  ```
2. Send a request to the app server to check whether the account has enabled biometric authentication. You can initiate biometric transaction authentication only after confirming that biometric authentication is enabled.
3. Before initiating biometric transaction authentication, retrieve the **authID** value obtained during [digital shield password setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-trustedauth-setpwd) from the server for the current account.
4. Initialize the signature session. For details, please refer to [Signing and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-arkts) of Universal Keystore Kit.
5. Call the transaction information processing API [procContentAuthentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationproccontentauthentication) of the digital shield service to apply for transaction information confirmation before initiating biometric authentication.
  ```
  async FaceAuthContent(indata: string, challenge: Uint8Array,
    assetName: string): Promise<trustedAuthentication.AuthToken> {
    try {
      let enrolledState = userAuth.getEnrolledState(userAuth.UserAuthType.FACE); // Obtain the face enrollment status.
      hilog.info(0x0000, 'testTag',
        `get current enrolled state success enrolledState = ${JSON.stringify(enrolledState)}`);
      let resArray: Uint8Array = await AssetUtils.QueryDataFromAssetStore(assetName);
      let credentialID: bigint = CryptoUtils.uint8ArrayToBigInt(resArray); // In actual use, replace the value with the credentialID of the account obtained from the server.
      const context = AppStorage.get('context') as Context;
      const buffer: ArrayBuffer = await CryptoUtils.ImportImage(); // Obtain the app logo image to be displayed on the TUI.
      const reqParams: trustedAuthentication.AuthReqParams = {
        reqType: trustedAuthentication.AuthType.AUTH_TYPE_FACE,
        authContent: indata.split ('\n') // Replace the value with the actual transaction information. Each element in the array occupies one line in the transaction information on the screen.
      }
      const label: trustedAuthentication.TUILable = {
        image: buffer,
        title: context.resourceManager.getStringSync($r('app.string.FaceVerification').id)
      }
      const result = await trustedAuthentication.procContentAuthentication(challenge, credentialID, reqParams, label);
      hilog.info(0x0000, 'testTag', 'Face Verification Success: ', result.authToken);
      return result;
    } catch (error) {
      hilog.error(0x0000, 'testTag', 'Face Verification Fail: ', error);
      throw new Error('Face Verification Fail: ' + (error as BusinessError).message);
    }
  }
  ```
6. Call the API provided by User Authentication Kit to start the BioAuthn control and [initiate authentication](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-authentication).
7. After the subscribed biometric authentication result is obtained, integrate the transaction information confirmation result and biometric authentication result, and initiate a biometric transaction authentication request.
  ```
   try {
     let session = await TrustedAuth.SignInit();
     hilog.info(DOMAIN, 'testTag', 'Signature Initialization success');
     let indata: string =
       this.resourceManager.getStringSync($r('app.string.Recipient').id) + ':' + this.receiver + '\n' +
       this.resourceManager.getStringSync($r('app.string.AccountNumber').id) + ':' + this.receiveAccount + '\n' +
       this.resourceManager.getStringSync($r('app.string.TradingAmount').id) + ':' + this.tradingAmount; // The signature content is the same as the transaction information displayed on the TUI in step 5.
     const tuiAuthToken: Uint8Array =
       await TrustedAuth.GetTUIAuthTokenBeforeBioVerify(indata, session, TUI_CONTENT_FACE_VERIFY, 'pin_label1'); // authToken obtained in step 5 for transaction confirmation
     let bioAuthToken: Uint8Array =
       await TrustedAuth.UserAuthBeforeSign(session, TUI_CONTENT_FACE_VERIFY); // authToken obtained in step 6 for biometric authentication
     let operType = trustedAuthentication.OperateType.OPERATE_TYPE_CONTENT_AUTH;
     let resignAuthToken =
       await trustedAuthentication.getBiometricAuthToken(operType, tuiAuthToken, bioAuthToken);
     await TrustedAuth.HuksSignAndVerify(indata, session, resignAuthToken.authToken) // Invoke the HUKS signature. Replace it with the certificate exported from the server during signature verification.
     // ...
   } catch (error) {
     hilog.error(DOMAIN, 'testTag', 'Face Verification Fail:', error);
     // ...
   }
  ```
8. Sign the returned **authToken** data and plaintext transaction information by referring to [Signing and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-arkts) of Universal Keystore Kit. Then end the session.
9. After the transaction information signature is verified successfully, compare the biometric credential ID used for the current transaction authentication with the bound biometric credential on the app server of the enterprise developer to ensure that they are the same.
