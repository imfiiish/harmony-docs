---
title: "Enabling Biometric Authentication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-trustedauth-enablebio
fileName: devicesecurity-trustedauth-enablebio
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Digital Shield Service > Biometric Binding, Authentication, and Unbinding"
updated: "2026-12-02 11:53:23"
---
# Enabling Biometric Authentication

#### Use Cases

1. In versions earlier than 6.1.1(24), this function is supported only on mobile phones. In 6.1.1(24) and later versions, this function is supported on PCs/2-in-1 devices and tablets with the TUI capability. You can call the checkConfirmUITextFormat API to check whether a device has the TUI capability. When an unsupported device calls the service APIs of the Digital Shield service, error code 1019100016 is returned.
2. The facial authentication function requires the device to have the 3D facial recognition capability. You can call the obtaining supported authentication capabilities API to check whether a device supports 3D facial recognition. Currently, only one fingerprint or face can be bound for payment authentication.
3. This function requires the app server of an enterprise developer to complete API access to support the device-cloud collaborative authentication process.

#### Constraints

In versions earlier than 6.1.1(24), this function is supported only on mobile phones. In 6.1.1(24) and later versions, this function is supported on mobile phones, some PCs/2-in-1 devices, and some tablets. The facial authentication function is supported only on devices that support **3D facial recognition**. Currently, only one fingerprint or face can be bound for payment authentication, and the app server of an enterprise developer must be used for device-cloud collaborative authentication. You can call the [obtaining supported authentication capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/obtain-supported-authentication-capabilities) API to check whether a device supports 3D facial recognition.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/zeB_jy-9SxCWYE9V6oCSMA/en-us_image_0000002828549709.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8365A825FE3A63546DA3F5536F5D55E85D67B9E28DB91A186C5789227CEA512)

#### API Description

For details about the APIs and their usage, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api).

| API | Description |
| --- | --- |
| [trustedAuthentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationtrustedauthentication)(challenge: Uint8Array, authID: bigint, label: TUILable): Promise<[AuthToken](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#authtoken)> | Authenticates the digital shield password. |
| [getBiometricAuthToken](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationgetbiometricauthtoken)(operType: [OperateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#operatetype), tuiAuthToken: Uint8Array, bioAuthToken: Uint8Array): Promise<AuthToken> | Obtains the **authToken** generated from biometric binding. |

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
2. Use the API provided by User Authentication Kit to [check whether the device has enrolled related credential information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetenrolledstate12).
3. Initialize the signature session. For details, please refer to [Signing and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-arkts) of Universal Keystore Kit.
4. Call the password authentication API [trustedAuthentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationtrustedauthentication) of the digital shield service to initiate a password authentication request before biometric authentication.
  ```
  async PwdVerify(challenge: Uint8Array, assetName: string): Promise<trustedAuthentication.AuthToken> {
    try {
      let resArray: Uint8Array = await AssetUtils.QueryDataFromAssetStore(assetName);
      let credentialID: bigint = CryptoUtils.uint8ArrayToBigInt(resArray);
      const context = AppStorage.get('context') as Context;
      const buffer: ArrayBuffer = await CryptoUtils.ImportImage();
      const label: trustedAuthentication.TUILable = {
        image: buffer,
        title: context.resourceManager.getStringSync($r('app.string.ShieldPwVerification').id)
      }
      const result = await trustedAuthentication.trustedAuthentication(challenge, credentialID, label);
      hilog.info(DOMAIN, 'testTag', 'DigitalShield password verification success: ', result.authToken.length,
        result.authToken);
      return result;
    } catch (error) {
      hilog.error(DOMAIN, 'testTag', 'DigitalShield password verification failed: ', error);
      throw new Error('DigitalShield password verification failed: ' + (error as BusinessError).message);
    }
  }
  ```
5. Call the API provided by User Authentication Kit to start the BioAuthn control and [initiate authentication](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-authentication).
6. After the subscribed biometric authentication result is obtained, integrate the digital shield password authentication result and biometric authentication result, and initiate a biometric binding request.
  ```
  try {
    let session = await TrustedAuth.SignInit();
    hilog.info(DOMAIN, 'testTag', 'Finish Signature Initialization');
    const tuiAuthToken: Uint8Array =
      await TrustedAuth.GetTUIAuthTokenBeforeBioVerify('placeholder', session, TUI_BIND_FACE, 'pin_label1'); // authToken obtained in step 6
    let bioAuthToken: Uint8Array =
      await TrustedAuth.UserAuthBeforeSign(session, TUI_BIND_FACE); // authToken obtained in step 7
    let operType = trustedAuthentication.OperateType.OPERATE_TYPE_BIOMETRIC_AUTH;
    let resignAuthToken =
      await trustedAuthentication.getBiometricAuthToken(operType, tuiAuthToken, bioAuthToken);
    let inputdata = 'placeholder';
    await TrustedAuth.bindFaceID(session.handle, resignAuthToken.authToken, inputdata)
    // ...
  } catch (error) {
    hilog.error(DOMAIN, 'testTag', 'Bind Face Fail:', error);
    // ...
  }
  ```
7. Sign the authToken data obtained from biometric binding by referring to [Signing and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-arkts) of Universal Keystore Kit. Then end the session.
8. The app of an enterprise developer can perform signature verification on the biometric feature obtained from the signature, and bind the biometric credential information to the account information on the app server.
