---
title: "Changing the Digital Shield Password"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-trustedauth-modifypwd
fileName: devicesecurity-trustedauth-modifypwd
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Digital Shield Service > Digital Shield Password Management Service"
updated: "2026-12-02 11:53:25"
---
# Changing the Digital Shield Password

#### Use Cases

After activating the digital shield, users can change the digital shield password after successful authentication using the old password.

#### Constraints

In versions earlier than 6.1.1(24), this function is supported only on mobile phones. In 6.1.1(24) and later versions, this function is supported on PCs/2-in-1 devices and tablets with the TUI capability. You can call the [checkConfirmUITextFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationcheckconfirmuitextformat) API to check whether a device has the TUI capability. When an unsupported device calls the service APIs of the Digital Shield service, error code 1019100016 is returned.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/UC4H94luTNChgr3EcHVMWg/en-us_image_0000002828669635.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2A88ACCAB00B78106BED95BC819FE6ACCA28A9A3E16E180DE99ABCA4C0528F6)

#### API Description

For details about the APIs and their usage, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api).

| API | Description |
| --- | --- |
| [modifyTrustedAuthenticationPwd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationmodifytrustedauthenticationpwd)(challenge: Uint8Array, pwdInfo: PasswordInfo, authID: bigint, label: TUILable): Promise<AuthToken> | Changes the digital shield password. |

#### Development Procedure

1. Import the huks module, trustedAuthentication module, and dependent modules.
  ```
  import { resourceManager } from '@kit.LocalizationKit'
  import { huks } from '@kit.UniversalKeystoreKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { trustedAuthentication } from '@kit.DeviceSecurityKit';
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { common } from '@kit.AbilityKit';
  ```
2. Before changing the password, retrieve the **authID** value obtained during [digital shield password setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-trustedauth-setpwd) from the server for the current account.
3. Initialize the signature session. For details, please refer to [Signing and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-arkts) of Universal Keystore Kit.
4. Call the password change API of the digital shield service to initiate a digital shield password change request.
  ```
  async ModifyPwd(challenge: Uint8Array, assetName: string): Promise<trustedAuthentication.AuthToken> {
    try {
      const passwordInfo: trustedAuthentication.PasswordInfo = {
        pwdType: trustedAuthentication.PasswordType.PASSWORD_TYPE_DIGITAL,
        pwdMaxLength: 10,
        pwdMinLength: 6,
        maxAuthFailCount: 6
      };
      let resArray: Uint8Array = await AssetUtils.QueryDataFromAssetStore(assetName);
      let credentialID: bigint = CryptoUtils.uint8ArrayToBigInt(resArray); // In actual use, replace the value with the credentialID of the account obtained from the server.
      const context = AppStorage.get('context') as Context;
      const buffer: ArrayBuffer = await CryptoUtils.ImportImage(); // Obtain the app logo image to be displayed on the TUI.
      const label: trustedAuthentication.TUILable = {
        image: buffer,
        title: context.resourceManager.getStringSync($r('app.string.ModifyShield').id)
      }
      const authInfo =
        await trustedAuthentication.modifyTrustedAuthenticationPwd(challenge, passwordInfo, credentialID, label);
      hilog.info(0x0000, 'testTag', 'Modify Shield Success: ', authInfo.authToken);
      return authInfo;
    } catch (error) {
      hilog.error(0x0000, 'testTag', 'Modify Shield Fail: ', error);
      throw new Error('Modify Shield Fail: ' + (error as BusinessError).message);
    }
  }
  ```
5. Sign the **authToken** obtained through password changing by referring to [Signing and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-arkts) of Universal Keystore Kit. Then end the session.
