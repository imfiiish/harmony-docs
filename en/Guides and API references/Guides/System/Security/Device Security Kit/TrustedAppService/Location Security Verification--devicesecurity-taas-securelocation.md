---
title: "Location Security Verification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-taas-securelocation
fileName: devicesecurity-taas-securelocation
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > TrustedAppService"
updated: "2026-12-02 11:53:05"
---
# Location Security Verification

#### Use Cases

Geographical location information obtained from the GPS hardware or network location is signed by creating an attestation key and initializing an attestation session, to ensure authenticity and integrity of the geographical location information.

#### Constraints

This feature requires that the device supports location security verification.

After calling [initializeAttestContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#initializeattestcontext) to initialize the attestation session for location security verification, you can call [getCurrentSecureLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#getcurrentsecurelocation) to obtain the data to verify location security. If the API call fails with [ATTEST_ERROR_LOCATION_SERVICE_UNAVAILABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-taas#section1011500014-location-service-unavailable) returned, the current device does not support location security verification. The following is an example:

```
// After the attestation session for location security verification is initialized, obtain the data to verify location security. The following uses the "Speed first" policy as an example:
const timeout = 5000; // Timeout interval for obtaining the data to verify location security, in milliseconds.
const priority = trustedAppService.LocatingPriority.PRIORITY_LOCATING_SPEED; // The "Speed first" policy is used.
try {
  return await trustedAppService.getCurrentSecureLocation(timeout, priority);
} catch (err) {
  const error = err as BusinessError;
  if (error.code == trustedAppService.AttestExceptionErrCode.ATTEST_ERROR_LOCATION_SERVICE_UNAVAILABLE) {
    hilog.error(0x0000, 'TrustedAppService', 'current device not support secure location');
  } else {
    hilog.error(0x0000, 'TrustedAppService',
      `Failed to get location by PRIORITY_LOCATING_SPEED. Code: ${error.code}, Message: ${error.message}`);
  }
  throw new Error(error.message);
}
```

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/xhvDLpLtRs2UetHxlEOgnQ/en-us_image_0000002828549705.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=436B7CA55EC7BFE8A5CBE6AF8147EDEC9CAB637EE27748B0EFCDD16B00057E90)

There are two priority policies for an app to obtain the data to verify location security: accuracy first and speed first. If the accuracy first policy is used, TrustedAppService returns the GPS location preferentially, and returns the network location if obtaining the GPS location times out. If the speed first policy is used, TrustedAppService returns the GPS or network location whichever is obtained first.

#### API Description

For details about the APIs and their usage, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api).

| API | Description |
| --- | --- |
| [createAttestKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#createattestkey)(options: AttestOptions): Promise<void> | Creates an attestation key. |
| [initializeAttestContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#initializeattestcontext)(userData: string, options: AttestOptions): Promise<AttestReturnResult> | Initializes an attestation session. |
| [finalizeAttestContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#finalizeattestcontext)(options: AttestOptions): Promise<void> | Ends an attestation session. |
| [destroyAttestKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#destroyattestkey)(): Promise<void> | Destroys an attestation key. |
| [getCurrentSecureLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#getcurrentsecurelocation)(timeout: number, priority: LocatingPriority): Promise<SecureLocation> | Obtains the data to verify location security. |

#### Development Procedure

1. Apply for the location permissions [ohos.permission.APPROXIMATELY_LOCATION](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionapproximately_location) and [ohos.permission.LOCATION](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionlocation). For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).
2. Import the trustedAppService module and dependent modules.
  ```
  import { trustedAppService } from '@kit.DeviceSecurityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { util } from '@kit.ArkTS';
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { cert } from '@kit.DeviceCertificateKit';
  import hilog from '@ohos.hilog';
  ```
3. Create an attestation key and initialize an attestation session.
  - Create an attestation key for location security verification:
    ```
    private async creatSecureLocationAttestKey(): Promise<void> {
      // Parameters for creating an attestation key.
      const createProperties: Array<trustedAppService.AttestParam> = [
        {
          tag: trustedAppService.AttestTag.ATTEST_TAG_ALGORITHM,
          value: trustedAppService.AttestKeyAlg.ATTEST_ALG_ECC
        },
        {
          tag: trustedAppService.AttestTag.ATTEST_TAG_KEY_SIZE,
          value: trustedAppService.AttestKeySize.ATTEST_ECC_KEY_SIZE_256
        }
      ];
      const createOptions: trustedAppService.AttestOptions = {
        properties: createProperties
      };
      // Create an attestation session.
      try {
        await trustedAppService.createAttestKey(createOptions);
        hilog.info(0x0000, 'TrustedAppService', 'createAttestKey successfully');
      } catch (error) {
        const err = error as BusinessError;
        hilog.error(0x0000, 'trustedappservice', `createattestkey failed, errCode: ${err.code}, errMsg: ${err.message}`);
        throw new Error(err.message);
      }
    }
    ```
  - Initialize an attestation session for location security verification:
    ```
    private async initSecureLocationAttestContext(): Promise<number> {
      try {
        // Parameters for initializing an attestation session.
        const deviceId = 0;
        const initProperties: Array<trustedAppService.AttestParam> = [
          {
            tag: trustedAppService.AttestTag.ATTEST_TAG_DEVICE_TYPE,
            value: trustedAppService.AttestType.ATTEST_TYPE_LOCATION
          },
          {
            tag: trustedAppService.AttestTag.ATTEST_TAG_DEVICE_ID,
            value: BigInt(deviceId) // This parameter does not take effect in secure location scenarios.
          }
        ];
        const initOptions: trustedAppService.AttestOptions = {
          properties: initProperties
        };
        let userData = 'trusted_app_service_default_userdata'; // Example value. Generate a value on your own, which contains 16 to 127 bytes.
        // Initialize an attestation session.
        const certChainResult = await trustedAppService.initializeAttestContext(userData, initOptions);
        if (certChainResult.certChains.length < 1) {
          throw new Error('empty returned cert chain');
        }
        // ...
        return 0;
      } catch (err) {
        const businessError = err as BusinessError;
        hilog.error(0x0000, 'TrustedAppService',
          `initializeAttestContext failed. errCode: ${businessError.code}, errMsg: ${businessError.message}`);
        const finalNumericCode = Number(String(businessError.code ?? '').replace('n', '').trim());
        return Number.isNaN(finalNumericCode) ? -1 : finalNumericCode;
      }
    }
    ```
4. Obtain the data to verify location security. The following uses the "Accuracy first" policy as an example:
  ```
  private async getSecureLocationByAccuracy(): Promise<trustedAppService.SecureLocation> {
    const timeout = 5000; // Timeout interval for obtaining the data to verify location security, in milliseconds.
    const priority = trustedAppService.LocatingPriority.PRIORITY_ACCURACY; // The "Accuracy first" policy is used.
    // Obtain the data to verify location security.
    try {
      return await trustedAppService.getCurrentSecureLocation(timeout, priority);
    } catch (err) {
      const error = err as BusinessError;
      hilog.error(0x0000, 'TrustedAppService',
        `Failed to get location by PRIORITY_ACCURACY. Code: ${error.code}, Message: ${error.message}`);
      throw new Error(error.message);
    }
  }
  ```
5. End the attestation session.
  ```
  private async finalizeSecureLocationAttestContext(): Promise<void> {
    // Parameters for ending the attestation session.
    const finalProperties: Array<trustedAppService.AttestParam> = [
      {
        tag: trustedAppService.AttestTag.ATTEST_TAG_DEVICE_TYPE,
        value: trustedAppService.AttestType.ATTEST_TYPE_LOCATION
      }
    ];
    const finalOptions: trustedAppService.AttestOptions = {
      properties: finalProperties,
    };
    // End the attestation session.
    try {
      await trustedAppService.finalizeAttestContext(finalOptions);
    } catch (err) {
      const error = err as BusinessError;
      hilog.error(0x0000, 'TrustedAppService',
        'Failed to finalize attest context, code: ${error.code}, message: ${error.message}');
    }
  }
  ```
  To destroy an attestation key, call the [destroyAttestKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#destroyattestkey) API after the attestation session ends. Image security verification, location security verification, and secure image compression and cropping share the same attestation key. Before destroying an attestation key, ensure that the other functions are not using the attestation key.
