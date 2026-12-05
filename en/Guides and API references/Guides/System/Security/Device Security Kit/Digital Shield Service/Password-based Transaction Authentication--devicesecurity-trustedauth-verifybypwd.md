---
title: "Password-based Transaction Authentication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-trustedauth-verifybypwd
fileName: devicesecurity-trustedauth-verifybypwd
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Digital Shield Service"
updated: "2026-12-02 11:53:12"
---
# Password-based Transaction Authentication

#### Use Cases

In the password-based transaction authentication scenario, the created digital shield password can be used to authenticate the transaction information, and the signature verification function provided by Universal Keystore Kit can be used to check whether transaction information has been tampered with, thereby enhancing security of the entire transaction process.

#### Constraints

In versions earlier than 6.1.1(24), this function is supported only on mobile phones. In 6.1.1(24) and later versions, this function is supported on PCs/2-in-1 devices and tablets with the TUI capability. You can call the [checkConfirmUITextFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationcheckconfirmuitextformat) API to check whether a device has the TUI capability. When an unsupported device calls the service APIs of the Digital Shield service, error code 1019100016 is returned.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/XJYpY-IoTl6rc_gyyS39Lw/en-us_image_0000002800109814.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4D7470B8FE627E85F57746418FC045F99A30A221BAE9917CF8D6CDDBCAE0F73)

#### API Description

For details about the APIs and their usage, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-trusted-auth).

| API | Description |
| --- | --- |
| [procContentAuthentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationproccontentauthentication)(challenge: Uint8Array, authID: bigint, authMsg: AuthReqParams, label: TUILable): Promise<AuthToken> | Processes transaction information. |

The transaction information format is described as follows:

1. **Flag format**: The format is **key:value|flag**. The options of **flag** are as follows:
  - 0: The content in this row is not displayed.
  - 1: The content is truncated and displayed in a single line (if the content exceeds one line, it is truncated).

- 2: The content is automatically wrapped (if the content exceeds one line, it is wrapped).

For example, if the transaction information is "receiving account name: Wang **|1", **key** is **receiving account name**, **value** is **Wang**, and **flag** is **1**. If the content exceeds one line, the content is truncated.

- When the vertical bar (|) appears in a line, the system parses the content in this format by default. If some transaction content is not output in this format, the content fails to be displayed.
- If the value cannot be displayed because the key of **flag=1** (truncation mode) is too long, the display fails.

1. Unmarked format: Enter the content directly (without the vertical bar |).

- The system displays all content completely. If the content exceeds one line, it is automatically wrapped.

1. Text display specifications:
  - The input font must be UTF-8.
  - If the entered character is a rare character, an asterisk (*) is displayed.

The specifications of the digital shield in the PC scenario are as follows:

1. **UI layout and display:**
  - The TUI is displayed in the center of the screen, and the transparent background area is the Rich Execution Environment (REE).
2. **Interaction modes:**
  - Mouse operations: After the TUI is displayed, the mouse can only be used to click on the REE interface and cannot be used to operate the TUI.
  - Button and touch controls: After the TUI is displayed, the device responds only to the button and touch controls within the TUI area.
  - Keyboard operations: After the TUI is displayed, users can only enter information using the built-in keyboard. To ensure information security, external keyboards are not supported.
3. **Specifications of the Digital Shield service in the keyboard operation scenario:**
  - On the TUI, you can enter digits, uppercase letters, lowercase letters, and special characters such as ! and @. You can also press Backspace to delete characters, press ESC to exit, and press Enter for line breaks or confirmation.
  - The TUI runs in a trusted execution environment (TEE). The built-in keyboard is in secure mode and cannot be used to enter information in areas outside the TUI, ensuring that sensitive data is protected in the TEE.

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
  import { util } from '@kit.ArkTS';
  ```
2. Before initiating transaction authentication, retrieve the **authID** value obtained during [digital shield password setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-trustedauth-setpwd) from the server for the current account.
3. Initialize the signature session. For details, please refer to [Signing and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-arkts) of Universal Keystore Kit.
  - When setting the signature key, set tag: huks.HuksTag.HUKS_TAG_KEY_SECURE_SIGN_TYPE to huks.HuksSecureSignType.HUKS_SECURE_SIGN_WITH_AUTHINFO in the key property set, to perform signature verification on the attached transaction information.
  ```
  function GetEccSignProperties(): Array<huks.HuksParam> {
    // Example of setting signature key properties.
    let properties: Array<huks.HuksParam> = [{
      tag: huks.HuksTag.HUKS_TAG_ALGORITHM,
      value: huks.HuksKeyAlg.HUKS_ALG_ECC
    }, {
      tag: huks.HuksTag.HUKS_TAG_KEY_SIZE,
      value: huks.HuksKeySize.HUKS_AES_KEY_SIZE_256
    }, {
      tag: huks.HuksTag.HUKS_TAG_PURPOSE,
      value: huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_SIGN
    }, {
      tag: huks.HuksTag.HUKS_TAG_DIGEST,
      value: huks.HuksKeyDigest.HUKS_DIGEST_SHA256
    },
      // Indicates that signature authentication is performed on the attached transaction information.
      {
        tag: huks.HuksTag.HUKS_TAG_KEY_SECURE_SIGN_TYPE,
        value: huks.HuksSecureSignType.HUKS_SECURE_SIGN_WITH_AUTHINFO
      }];
    return properties;
  }
  ```
4. Call the transaction authentication API to initiate a password-based transaction authentication request. After the password is authenticated, the **authToken** carrying the transaction information hash is obtained.
  ```
  async ContentVerifyByPwd(indata: string, challenge: Uint8Array,
    assetName: string): Promise<trustedAuthentication.AuthToken> {
    try {
      let resArray: Uint8Array = await AssetUtils.QueryDataFromAssetStore(assetName);
      let credentialID: bigint = CryptoUtils.uint8ArrayToBigInt(resArray); // In actual use, replace the value with the credentialID of the account obtained from the server.
      const context = AppStorage.get('context') as Context;
      const buffer: ArrayBuffer = await CryptoUtils.ImportImage(); // Obtain the app logo image to be displayed on the TUI.
      const reqParams: trustedAuthentication.AuthReqParams = {
        reqType: trustedAuthentication.AuthType.AUTH_TYPE_TUI_PIN,
        authContent: indata.split ('\n') // Replace the value with the actual transaction information. Each element in the array occupies one line in the transaction information on the screen.
      }
      const label: trustedAuthentication.TUILable = {
        image: buffer,
        title: context.resourceManager.getStringSync($r('app.string.PINVerification').id)
      }
      const result = await trustedAuthentication.procContentAuthentication(challenge, credentialID, reqParams, label);
      hilog.info(0x0000, 'testTag', 'Pin Verification Success: ', result.authToken);
      return result;
    } catch (error) {
      hilog.error(0x0000, 'testTag', 'Pin Verification Fail: ', error);
      throw new Error('Pin Verification Fail: ' + (error as BusinessError).message);
    }
  }
  ```
5. Perform signature verification on the authToken data of the transaction information by referring to [ECC/SHA-256/Signature type with authentication information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-arkts#eccsha-256signature-type-with-authentication-information) of Universal Keystore Kit. Then end the session.
  The input transaction information during transaction authentication is in the following format:
  ```
  // Example transaction information.
  authContent: ["User: John xx", "Account: 95588180804408xxxx", "Transaction amount: 1000000000"];
  ```
  Since **inputData** for signature verification by Universal Keystore Kit is a Uint8Array, you need to combine all the elements in the transaction information using **\n** and then convert the result from UTF-8 into a Uint8Array.
  ```
  function encodeUtf8(s: string): number[] {
    const encoder = new util.TextEncoder();
    const dest = new Uint8Array(s.length * 4);
    const result = encoder.encodeIntoUint8Array(s, dest);
    const encodedBytes = dest.subarray(0, result.written);
    return Array.from(encodedBytes);
  }
  ```
6. Verify the signature data by referring to [Signing and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-arkts) of Universal Keystore Kit. If the signature verification is successful, the bank transfer can be completed for the corresponding account.
