---
title: "Location Security Verification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-devicesecurity-taas-securelocation
fileName: atomic-devicesecurity-taas-securelocation
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Security > Device Security > TrustedAppService"
updated: "2026-11-19 02:50:32"
---
# Location Security Verification

#### Use Cases

Geographical location information obtained from the GPS hardware or network location is signed by creating an attestation key and initializing an attestation session, to ensure authenticity and integrity of the geographical location information.

#### Constraints

This feature requires that the device supports location security verification.

After calling [initializeAttestContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#initializeattestcontext) to initialize the attestation session for location security verification, you can call [getCurrentSecureLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#getcurrentsecurelocation) to obtain the data to verify location security. If the API call fails with [ATTEST_ERROR_LOCATION_SERVICE_UNAVAILABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-taas#section1011500014-location-service-unavailable) returned, the current device does not support location security verification. The following is an example:

```
import { trustedAppService } from '@kit.DeviceSecurityKit';
import { BusinessError } from '@kit.BasicServicesKit';

// After the attestation session for location security verification is initialized, obtain the data to verify location security. The following uses the "Accuracy first" policy as an example:
const timeout = 5000; // Timeout interval for obtaining the data to verify location security, in milliseconds.
const priority = trustedAppService.LocatingPriority.PRIORITY_ACCURACY; // The "Accuracy first" policy is used.
let secureLocation: trustedAppService.SecureLocation;
// Obtain the data to verify location security.
try {
  secureLocation = await trustedAppService.getCurrentSecureLocation(timeout, priority);
} catch (err) {
  const error = err as BusinessError;
  if (error.code == trustedAppService.AttestExceptionErrCode.ATTEST_ERROR_LOCATION_SERVICE_UNAVAILABLE) {
      console.error(`current device not support secure location`);
  } else {
      console.error(`Failed to get current secure location, message:${error.message}, code:${error.code}`);
  }
}
```

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/K0FGGXwNQ4ihKiGgan-nVw/en-us_image_0000002816266847.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BDF828C59DD8AC228D2336CA5EB96F7A90D5A1FA8F8659820D1CFE6072A31A2)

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
2. Import the **TrustedAppService** module.
  ```
  import { trustedAppService } from '@kit.DeviceSecurityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
3. Create an attestation key and initialize an attestation session.
  ```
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
  // Parameters for initializing an attestation session.
  const userData = "trusted_app_service_demo" // Example value. Generate a value on your own, which contains 16 to 127 bytes.
  const initProperties: Array<trustedAppService.AttestParam> = [
    {
      tag: trustedAppService.AttestTag.ATTEST_TAG_DEVICE_TYPE,
      value: trustedAppService.AttestType.ATTEST_TYPE_LOCATION
    },
    {
      tag: trustedAppService.AttestTag.ATTEST_TAG_DEVICE_ID,
      value: BigInt(0) // This parameter does not take effect in the location security verification scenario.
    }
  ];
  const initOptions: trustedAppService.AttestOptions = {
    properties: initProperties
  };
  // Create an attestation key and initialize an attestation session.
  let certChainList: Array<string>;
  try {
    await trustedAppService.createAttestKey(createOptions);
    const result = await trustedAppService.initializeAttestContext(userData, initOptions);
    certChainList = result.certChains;
  } catch (err) {
    const error = err as BusinessError;
    console.error(`Failed to initialize attest context, message:${error.message}, code:${error.code}`);
  }
  ```
4. Obtain the data to verify location security. The following uses the "Accuracy first" policy as an example:
  ```
  const timeout = 5000; // Timeout interval for obtaining the data to verify location security, in milliseconds.
  const priority = trustedAppService.LocatingPriority.PRIORITY_ACCURACY; // The "Accuracy first" policy is used.
  let secureLocation: trustedAppService.SecureLocation;
  // Obtain the data to verify location security.
  try {
    secureLocation = await trustedAppService.getCurrentSecureLocation(timeout, priority);
  } catch (err) {
    const error = err as BusinessError;
    console.error(`Failed to get current secure location, message:${error.message}, code:${error.code}`);
  }
  ```
5. Ends an attestation session.
  ```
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
    console.error(`Failed to finalize attest context, message:${error.message}, code:${error.code}`);
  }
  ```
  To destroy an attestation key, call the [destroyAttestKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api#destroyattestkey) API after the attestation session ends.
