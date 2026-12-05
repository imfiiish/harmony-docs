---
title: "Verifying the Signature"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-devicesecurity-taas-verifysignature
fileName: atomic-devicesecurity-taas-verifysignature
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Security > Device Security > TrustedAppService > Signature Verification"
updated: "2026-11-19 02:50:34"
---
# Verifying the Signature

To perform on-device verification of the signature on a secure geographical location, you can use [Crypto Architecture Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-architecture-kit-intro). For details, please refer to [Signing and Signature Verification with an ECDSA Key Pair](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-ecdsa-sign-sig-verify) in the development guide.

You are advised to verify the signature on a secure geographical location on your app server. For details, please refer to [Device Certificate Kit Server-Side Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/device-attestation-servers).

#### Format of the Data to Verify Location Security

For details about the structure of the data to verify location security, please refer to [TrustedAppService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api).

To verify the signature in the data to verify location security, the data in the returned structure needs to be concatenated into a character string. The format requirements are as follows:

1. The data must be arranged in the following order: latitude, longitude, altitude, accuracy, timestamp, and user data.
2. The latitude, longitude, and altitude are floating-point numbers accurate to 15 decimal places. The accuracy is a floating-point number accurate to 6 decimal places. The timestamp is a 64-bit positive integer. The user data is a character string.
3. Use commas (,) to separate different parts of data.

The signature data is encoded using Base64. The following is the reference code for obtaining the signature and the original data that is signed. Note that the reference code does not include exception handling, which should be implemented by yourself based on service needs.

```
import { trustedAppService } from '@kit.DeviceSecurityKit';
import { util } from '@kit.ArkTS';

// The following are sample values, provided only to demonstrate how to obtain the original data and signature data.
const location: trustedAppService.Location = {
  latitude: 40.053903635898685,
  longitude: 116.17356591910897,
  altitude: 0,
  accuracy: 11.160304069519043,
  timestamp: 1722151680187
};
const userData = "trusted_app_service_userdata";
const secureLocation: trustedAppService.SecureLocation = {
  originalLocation: location,
  userData: userData,
  signature: "MEQCIEAcJHgaU8aAoMqD1wgoxiXR5I4jmwVG6ncgSKkW4uBHAiBnfv96T+gt1ef83kNZ+U0gBLsq9byuBLP1RBx30hByuQ=="
};
// Obtain the original data.
const originString = secureLocation.originalLocation.latitude.toFixed(15) + ',' +
  secureLocation.originalLocation.longitude.toFixed(15) + ',' +
  secureLocation.originalLocation.altitude.toFixed(15) + ',' +
  secureLocation.originalLocation.accuracy.toFixed(6) + ',' +
  secureLocation.originalLocation.timestamp + ',' + secureLocation.userData.toString();
const textEncoder = new util.TextEncoder();
const originData = textEncoder.encodeInto(originString);
// Obtain the signature data.
const base64Helper = new util.Base64Helper();
const signatureData = base64Helper.decodeSync(secureLocation.signature.toString());
```

#### Verifying the Signature

The following provides the reference code for signature verification based on the original data and signature data obtained in [Location Security Verification](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-devicesecurity-taas-securelocation). Note that the reference code does not include exception handling, which should be implemented by yourself based on service needs.

1. Obtain the public key from an anonymous certificate chain.
  ```
  import { cert } from '@kit.DeviceCertificateKit';
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { util } from '@kit.ArkTS';
  import { trustedAppService } from '@kit.DeviceSecurityKit';
  
  // Take location security verification as an example (ignoring exception handling).
  const userData = "trusted_app_service_demo";
  const deviceId = 7483679320805398131;
  const initProperties: Array<trustedAppService.AttestParam> = [
    {
      tag: trustedAppService.AttestTag.ATTEST_TAG_DEVICE_TYPE,
      value: trustedAppService.AttestType.ATTEST_TYPE_LOCATION
    },
    {
      tag: trustedAppService.AttestTag.ATTEST_TAG_DEVICE_ID,
      value: BigInt(deviceId)
    }
  ];
  const initOptions: trustedAppService.AttestOptions = {
    properties: initProperties
  };
  const returnResult = await trustedAppService.initializeAttestContext(userData, initOptions);
  // Parse the anonymous certificate chain data to obtain the level-3 certificate.
  const certChain = returnResult.certChains;
  const certList = certChain[0].split('-----BEGIN CERTIFICATE-----');
  const thirdCert = '-----BEGIN CERTIFICATE-----' + certList[1];
  // Obtain the public key.
  const textEncoder = new util.TextEncoder();
  const encodingBlob: cert.EncodingBlob = {
    data: textEncoder.encodeInto(thirdCert),
    encodingFormat: cert.EncodingFormat.FORMAT_PEM
  };
  const x509Cert = await cert.createX509Cert(encodingBlob);
  const asyKeyGenerator = cryptoFramework.createAsyKeyGenerator('ECC256');
  const keyPair = asyKeyGenerator.convertKeySync(x509Cert.getPublicKey().getEncoded(), null);
  const pubKey = keyPair.pubKey; // The public key in the certificate needs to be converted into a format required by the cryptoFramework.
  ```
2. Create a **verify** instance whose asymmetric key type is **ECC256** and digest algorithm is **SHA256**, and use the public key obtained in step 1 for initialization.
  ```
  const verifier = cryptoFramework.createVerify('ECC256|SHA256');
  verifier.initSync(pubKey);
  ```
3. Use the original data and signature data to verify the signature.
  ```
  const originData = ...; // Use the obtained location security data.
  const signatureData = ...; // Use the obtained signature data.
  const inputData: cryptoFramework.DataBlob = {
    data: new Uint8Array(originData)
  };
  const signature: cryptoFramework.DataBlob = {
    data: new Uint8Array(signatureData)
  };
  // Verify the signature data.
  const result = verifier.verifySync(inputData, signature);
  ```
