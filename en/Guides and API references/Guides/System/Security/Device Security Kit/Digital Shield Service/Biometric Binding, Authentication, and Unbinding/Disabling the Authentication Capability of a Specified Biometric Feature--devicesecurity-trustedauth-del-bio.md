---
title: "Disabling the Authentication Capability of a Specified Biometric Feature"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-trustedauth-del-bio
fileName: devicesecurity-trustedauth-del-bio
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Digital Shield Service > Biometric Binding, Authentication, and Unbinding"
updated: "2026-12-02 11:53:28"
---
# Disabling the Authentication Capability of a Specified Biometric Feature

#### Use Cases

Users can disable the authentication capability of a specified biometric feature by specifying the biometric information.

#### Constraints

1. In versions earlier than 6.1.1(24), this function is supported only on mobile phones. In 6.1.1(24) and later versions, this function is supported on PCs/2-in-1 devices and tablets with the TUI capability. You can call the checkConfirmUITextFormat API to check whether a device has the TUI capability. When an unsupported device calls the service APIs of the Digital Shield service, error code 1019100016 is returned.
2. This function requires the app server of an enterprise developer to complete API access to support the device-cloud collaborative authentication process.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/r_kb1V5aTje40c_WO_wZdw/en-us_image_0000002800269752.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CF3B2C52444923B650FD5EFEDB3873E157971DA8FB9DC2C80D831F07429F127)

#### API Description

For details about the APIs and their usage, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-trusted-auth).

| API | Description |
| --- | --- |
| [disableTrustedBioAuthentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#trustedauthenticationdisabletrustedbioauthentication)(authID: bigint, authType: [AuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-trusted-auth-api#authtype)): Promise<void> | Disables the authentication capability of a specified biometric feature. |

#### Development Procedure

1. Import the trustedAuthentication module and dependent modules.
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
2. Send a request to the app server to check whether the account has enabled biometric authentication. You can initiate a request to disable the authentication capability of a specified biometric feature only after confirming that biometric authentication is enabled.
3. Before initiating a request to disable the authentication capability of a specified biometric feature, retrieve the **authID** value obtained during [digital shield password setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-trustedauth-setpwd) from the server for the current account.
4. Call the API provided by the digital shield service to disable the authentication capability of a specified biometric feature.
  ```
  async disableTrustedBioAuthentication(assetName: string, authType: number): Promise<void> {
    try {
      let resArray: Uint8Array = await AssetUtils.QueryDataFromAssetStore(assetName);
      let credentialID: bigint = CryptoUtils.uint8ArrayToBigInt(resArray); // In actual use, replace the value with the credentialID of the account obtained from the server.
      await trustedAuthentication.disableTrustedBioAuthentication(credentialID, authType);
      hilog.info(0x0000, 'testTag', 'unBound success');
    } catch (error) {
      hilog.error(0x0000, 'testTag', 'unBound fail', JSON.stringify(error));
      throw new Error('unBound fail' + (error as BusinessError).message);
    }
  }
  ```
5. After receiving the unbinding success result from the device, unbind the specified biometric feature information from the app server.
