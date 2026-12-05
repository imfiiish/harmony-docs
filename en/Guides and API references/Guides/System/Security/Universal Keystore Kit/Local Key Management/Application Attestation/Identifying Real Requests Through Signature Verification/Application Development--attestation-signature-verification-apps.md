---
title: "Application Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/attestation-signature-verification-apps
fileName: attestation-signature-verification-apps
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Application Attestation > Identifying Real Requests Through Signature Verification"
updated: "2026-12-02 11:53:31"
---
# Application Development

#### API Description

[Universal Keystore Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-overview) provides the APIs. For details about the related operations, see:

- [About This Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-overview)
- [Checking a Key (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-check-key-arkts)
- [Checking a Key (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-check-key-ndk)
- [Generating a Key (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-generation-arkts)
- [Generating a Key (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-generation-ndk)
- [Online Anonymous Key Attestation (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-anon-attestation-arkts)
- [Online Anonymous Key Attestation (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-anon-attestation-ndk)
- [Offline Anonymous Key Attestation (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-offline-anon-attestation-arkts)
- [Signing and Signature Verification (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-arkts)
- [Signing and Signature Verification (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-signing-signature-verification-ndk)

#### Prerequisites

Before using the application private key to sign service requests, ensure that the application public/private key pair has been created and the application public key has been saved on the server. For details, see the following:

- [Checking the Public/Private Key Pair of an Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/device-attestation-apps#checking-the-publicprivate-key-pair-of-an-application)
- [Creating a Public/Private Key Pair for an Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/device-attestation-apps#creating-a-publicprivate-key-pair-for-an-application)
- [Attesting the Application Public Key and Application ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/device-attestation-apps#attesting-the-application-public-key-and-application-id)

#### Signing Service Request Data Using the Application Private Key

After key attestation is successful, the application can use the attested key to protect the service request in some security-sensitive device-cloud services.

An application can call the Universal Keystore Kit signing APIs to sign service request data (such as the body of an HTTP request) using the application private key, and then add the signature data to the request (such as the header field of the HTTP request). To facilitate the application server to search for the application public key for signature verification, the application public key ID should be carried in the service request.

Security suggestion: To prevent replay attacks when a service request is sent, you are advised to obtain a one-time challenge from the application server. The application server uses a random number to generate a challenge and caches it to the server.

**Example**

```
import { huks } from '@kit.UniversalKeystoreKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { util } from '@kit.ArkTS';

let keyAlias = 'serviceKey_user01'; // Service key alias.
let handle: number;
let plaintext = '123456'; // Plaintext data to be signed, which contains the challenge returned by the server.
let signature: Uint8Array; // Variable for storing the signature data.

function StringToUint8Array(str: String) {
  let arr: number[] = new Array();
  for (let i = 0, j = str.length; i < j; ++i) {
    arr.push(str.charCodeAt(i));
  }
  return new Uint8Array(arr);
}

function GetSignProperties() {
  let properties: Array<huks.HuksParam> = new Array();
  let index = 0;
  properties[index++] = {
    tag: huks.HuksTag.HUKS_TAG_ALGORITHM,
    value: huks.HuksKeyAlg.HUKS_ALG_ECC
  };
  properties[index++] = {
    tag: huks.HuksTag.HUKS_TAG_KEY_SIZE,
    value: huks.HuksKeySize.HUKS_AES_KEY_SIZE_256
  };
  properties[index++] = {
    tag: huks.HuksTag.HUKS_TAG_PURPOSE,
    value: huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_SIGN
  };
  properties[index++] = {
    tag: huks.HuksTag.HUKS_TAG_DIGEST,
    value: huks.HuksKeyDigest.HUKS_DIGEST_SHA256
  }
  return properties;
}

async function Sign(keyAlias: string, plaintext: string) {
  let signProperties = GetSignProperties();
  let options: huks.HuksOptions = {
    properties: signProperties,
    inData: StringToUint8Array(plaintext)
  }
  await huks.initSession(keyAlias, options)
    .then((data) => {
      handle = data.handle;
    }).catch((err: BusinessError) => {
      console.error(`promise: init sign failed, error: ` + err.message);
    })
  await huks.finishSession(handle, options)
    .then((data) => {
      signature = data.outData as Uint8Array;
  
      let base64 = new util.Base64Helper();
      let signatureBase64 = base64.encodeToStringSync(signature);
      // TODO: Send the Base64-encoded signature (variable signatureBase64) to the cloud server. The following sample code logs the signature for debugging. Commercial code does not need to log the signature.
      console.info(`sign success, result:` + signatureBase64);
  
    }).catch((err: BusinessError) => {
      console.error(`promise: sign failed, error: ` + err.message);
    })
}
```
