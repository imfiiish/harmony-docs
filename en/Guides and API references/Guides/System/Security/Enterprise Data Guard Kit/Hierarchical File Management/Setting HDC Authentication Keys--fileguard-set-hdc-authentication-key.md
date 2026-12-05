---
title: "Setting HDC Authentication Keys"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-set-hdc-authentication-key
fileName: fileguard-set-hdc-authentication-key
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Hierarchical File Management"
updated: "2026-12-02 11:53:22"
---
# Setting HDC Authentication Keys

Since version 6.1.1(24), the API for setting [HDC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc) authentication keys is available for security debugging on enterprise devices, enabling more robust device security.

#### Use Cases

This API sets HDC authentication keys for both upper and lower devices, ensuring that connections and debugging are permitted only when both parties belong to the same enterprise. This effectively prevents enterprise assets from being tampered with or disclosed.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard).

| API | Description |
| --- | --- |
| [setHdcAuthenticationKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#sethdcauthenticationkey)(devType: AuthenticateDeviceType, keyType: AuthenticateKeyType, key: Uint8Array): Promise<void> | Sets HDC authentication keys between the upper and lower devices using a promise. |

#### Development Procedure

1. Generate a 3072-bit RSA key pair locally using OpenSSL.
  Generate a private key using OpenSSL:
  ```
  openssl genpkey -algorithm RSA -out private_key_3072.pem -pkeyopt rsa_keygen_bits:3072
  ```
  Generate a public key based on the private key:
  ```
  openssl rsa -in private_key_3072.pem -pubout -out public_key_3072.pem
  ```
2. Import required modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
3. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [setHdcAuthenticationKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#sethdcauthenticationkey) API to set the HDC authentication keys between the upper and lower devices. The upper device must issue the private key, while the lower device issues the public key, enabling secure debugging of the lower device by the upper device.
  ```
  const TAG: string = 'FileGuard_HDCAuthenticationKey';
  const DOMAIN: number = 0x0000;
  
  /**
   * Set the HDC authentication keys between the upper and lower devices and return the result asynchronously using a promise.
   * This example is for reference only. During the call, you need to set the private key of the upper device and the public key of the lower device separately to perform HDC security debugging.
   */
  function testSetHdcAuthenticationKey() {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    let devType: fileGuard.AuthenticateDeviceType = fileGuard.AuthenticateDeviceType.UPPER;
    let keyType: fileGuard.AuthenticateKeyType = fileGuard.AuthenticateKeyType.PRIVATE_KEY;
    // Convert the key into the Uint8Array type.
    let key: Uint8Array = new Uint8Array([0]);
  
    guard.setHdcAuthenticationKey(devType, keyType, key).then(() => {
      hilog.info(DOMAIN, TAG, `Succeeded in setting the HDC authentication key.`);
    }).catch((error: BusinessError) => {
      hilog.error(DOMAIN, TAG,
        `Failed to set the HDC authentication key. Code: ${error.code}, message: ${error.message}.`);
    })
  }
  ```
