---
title: "Verifying the Signature"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-taas-verifysignature
fileName: devicesecurity-taas-verifysignature
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > TrustedAppService > Signature Verification"
updated: "2026-12-02 11:53:25"
---
# Verifying the Signature

To perform on-device verification of the signature on a secure image or geographical location, you can use [Crypto Architecture Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-architecture-kit-intro). For details, please refer to [Signing and Signature Verification with an ECDSA Key Pair](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-ecdsa-sign-sig-verify).

You are advised to verify the signature of image data or geographical location data on your app server. For details, please refer to [Device Certificate Kit Server-Side Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/device-attestation-servers).

#### Import dependent modules.

```
import { trustedAppService } from '@kit.DeviceSecurityKit';
import { cert } from '@kit.DeviceCertificateKit';
import { util } from '@kit.ArkTS';
import { BusinessError } from '@kit.BasicServicesKit';
import { cryptoFramework } from '@kit.CryptoArchitectureKit';
```

#### Obtaining the Signature Data

#### Format of the Data to Verify Image Security

The structure of the data to verify image security is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/SOMojgDcR7aKvJXMIB2DzQ/en-us_image_0000002800269748.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=844366DC9A3E0EF3FA6B21DFC6341A0826393C8CA9118B57019EF4569729C02F)

The user data and image data are the original data to be signed. The image data has a fixed length of 460,800 bytes. The signature data is encoded using Base64. Your app needs to parse these parts of data to verify the signature. The sample code is as follows:

```
// Obtain the original data to be signed.
const view = new DataView(secureImageBuffer); // secureImageBuffer: Replace it with the secure image buffer obtained from Camera Engine.
const imageBufferLength = 460800; // The image buffer has a fixed length of 460,800 bytes.
const userDataLength = view.getUint32(0, true); // Obtain the user data length.
const originData = secureImageBuffer.slice(4, 4 + userDataLength + imageBufferLength);
// Obtain the signature data.
const maxSignatureLength = 512;
const signatureBuffer = secureImageBuffer.slice(4 + userDataLength + imageBufferLength,
  4 + userDataLength + imageBufferLength + maxSignatureLength);
const signatureString = String.fromCharCode(...new Uint8Array(signatureBuffer).filter(code => code !== 0));
const base64Helper = new util.Base64Helper();
const signature = base64Helper.decodeSync(signatureString);
```

#### Format of the Secure Image Data After Compression and Cropping

The structure of the secure image data after compression and cropping is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/8YOUEllLR-WPksxKUia7pQ/en-us_image_0000002800109812.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DADBF091136F2946D20C95972B7E0B111940480A9C6FA7F88FB6F0445D29568)

The returned secure image data after processing contains the following information:

1. **Magic**: The default value is **0x53494D47** currently. You can check the value of **Magic** to verify the correctness of returned image data.
2. **Version**: The default value is **1** currently. You can check the value of **Version** to verify the correctness of returned image data.
3. User data length (16 to 127 bytes) and user data: The user data is passed when you call **initializeAttestContext** to initialize the attestation session.
4. Image data length, image width (unit: pixel, value range: 0–640), image height (unit: pixel, value range: 0–480), and image data
5. Signature data: encoded using Base64

The user data and image data are the original data to be signed. Your app needs to parse these parts of data to verify the signature. The sample code is as follows:

```
const view = new DataView(secureImageBuffer); // secureImageBuffer: Replace it with the secure image buffer obtained from Camera Engine.
let offset = 0;
const magic = view.getUint32(offset, true); // Obtain the Magic field of the secure image. Its default value is 0x53494D47.
if (magic != 0x53494D47) {
  throw new Error('invalid magic of processed secure image');
}
offset += 4;
const version = view.getUint32(offset, true); // Obtain the Version field of the secure image. Its default value is 1.
if (version != 1) {
  throw new Error('invalid version of processed secure image');
}
offset += 4;
const userDataLength = view.getUint32(offset, true); // Obtain the user data length.
offset += 4;
const userdata = secureImageBuffer.slice(offset, offset + userDataLength);
offset += userDataLength;
const imageLen = view.getUint32(offset, true); // Obtain the length of the image data after compression and cropping.
offset += 4;
const imageWidth = view.getUint32(offset, true); // Obtain the image width, in pixels.
offset += 4;
const imageHeight = view.getUint32(offset, true); // Obtain the image height, in pixels.
offset += 4;
const imageBuffer = secureImageBuffer.slice(offset, offset + imageLen);
offset += imageLen;
const totalLength = userdata.byteLength + imageBuffer.byteLength;
// Obtain the original data to be signed.
const originData = new Uint8Array(new ArrayBuffer(totalLength));
originData.set(new Uint8Array(userdata), 0);
originData.set(new Uint8Array(imageBuffer), userdata.byteLength);
// Obtain the signature data.
const maxSignatureLength = 512;
const signatureBuffer = secureImageBuffer.slice(offset, offset + maxSignatureLength);
const signatureString = String.fromCharCode(...new Uint8Array(signatureBuffer).filter(code => code !== 0));
const base64Helper = new util.Base64Helper();
const signature = base64Helper.decodeSync(signatureString);
```

#### Format of the Data to Verify Location Security

For details about the structure of the data to verify location security, please refer to [TrustedAppService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-taas-api).

To verify the signature in the data to verify location security, the data in the returned structure needs to be concatenated into a character string. The format requirements are as follows:

1. The data must be arranged in the following order: latitude, longitude, altitude, accuracy, timestamp, and user data.
2. The latitude, longitude, and altitude are floating-point numbers accurate to 15 decimal places. The accuracy is a floating-point number accurate to 6 decimal places. The timestamp is a 64-bit positive integer. The user data is a character string.
3. Use commas (,) to separate different parts of data.

The signature data is encoded using Base64. The following is the reference code for obtaining the signature and the original data that is signed. Note that the reference code does not include exception handling, which should be implemented by yourself based on service needs.

```
// The following are sample values, provided only to demonstrate how to obtain the original data and signature data.
const location: trustedAppService.Location = {
  latitude: 40.053903635898685,
  longitude: 116.17356591910897,
  altitude: 0,
  accuracy: 11.160304069519043,
  timestamp: 1722151680187
};
const userData = 'trusted_app_service_default_userdata';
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
const signature = base64Helper.decodeSync(secureLocation.signature.toString());
```

#### Verifying the Signature

Image security verification and location security verification share the same attestation key. Therefore, the signature verification process is the same. The following provides the reference code for signature verification based on the original data and signature data obtained in [Image Security Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-taas-securecamera) and [Location Security Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-taas-securelocation). Note that the reference code does not include exception handling, which should be implemented by yourself based on service needs.

1. Obtain the public key from an anonymous certificate chain.
  ```
  // returnResult is the result returned by initializeAttestContext.
  public async getPubKeyFromCertChain(returnResult: trustedAppService.AttestReturnResult): Promise<cryptoFramework.PubKey> {
    try {
      // Parse the anonymous certificate chain data to obtain the level-3 certificate.
      const certChain: Array<string> = returnResult.certChains;
      // certArray[0]: empty string; certArray[1]: leaf certificate entity; certArray[2]: intermediate certificate body; certArray[3]: root certificate body
      const certList: Array<string> = certChain[0].split('-----BEGIN CERTIFICATE-----');
      const thirdCert = '-----BEGIN CERTIFICATE-----' + certList[1];
      // Obtain the public key.
      const textEncoder = new util.TextEncoder();
      const encodingBlob: cert.EncodingBlob = {
        data: textEncoder.encodeInto(thirdCert),
        encodingFormat: cert.EncodingFormat.FORMAT_PEM
      };
      const x509Cert = await cert.createX509Cert(encodingBlob);
      const asyKeyGenerator = cryptoFramework.createAsyKeyGenerator('ECC256'); // The algorithm specification must be the same as the KeySize input parameter of the CreateAttestKey function.
      const keyPair = asyKeyGenerator.convertKeySync(x509Cert.getPublicKey().getEncoded(), null);
      const pubKey = keyPair.pubKey; // The public key in the certificate needs to be converted into a format required by the cryptoFramework.
      return pubKey;
    } catch (err) {
      throw new Error((err as BusinessError).message);
    }
  }
  ```
2. Create a **verify** instance whose asymmetric key type is **ECC256** and digest algorithm is **SHA256**, and use the public key obtained in step 1 for initialization.
  ```
  const verifier = cryptoFramework.createVerify('ECC256|SHA256'); // The algorithm specification must be the same as the KeySize input parameter of the CreateAttestKey function.
  verifier.initSync(pubKey);
  ```
3. Use the original data and signature data to verify the signature.
  ```
  const inputData: cryptoFramework.DataBlob = {
    data: new Uint8Array(originData) // originData: Use the obtained raw data of the secure image or secure geographical location.
  };
  const signatureData: cryptoFramework.DataBlob = {
    data: new Uint8Array(signature) // signature: Use the obtained signature
  }
  // Verify the signature data.
  const result = verifier.verifySync(inputData, signatureData);
  ```
