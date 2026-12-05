---
title: "Converting SM2 Signature Formats (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-sm2-sign-data-format-conversion
fileName: crypto-sm2-sign-data-format-conversion
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Signing and Signature Verification"
updated: "2026-12-02 11:53:20"
---
# Converting SM2 Signature Formats (ArkTS)

HarmonyOS supports the conversion between the DER and R|S formats.

You can specify SM2 signature data and convert it into DER-format signature data. Conversely, they can also extract the specific SM2 signature data from DER-format signature data.

**Specifying the Signature Parameters and Converting Them to DER Format**

1. Construct an [EccSignatureSpec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#eccsignaturespec20) object to specify the SM2 signature parameters.
2. Call [genEccSignature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#geneccsignature20) and pass in the EccSignatureSpec object to convert it into DER-format SM2 signature data.

```
import { cryptoFramework } from '@kit.CryptoArchitectureKit';
import { BusinessError } from '@kit.BasicServicesKit';

function testSm2SignDataRsToDer() {
  try {
    let spec: cryptoFramework.EccSignatureSpec = {
      r: BigInt('97726608965854271693043443511967021777934035174185659091642456228829830775155'),
      s: BigInt('23084224202834231287427338597254751764391338275617140205467537273296855150376'),
    };

    let data = cryptoFramework.SignatureUtils.genEccSignature(spec);
    console.info('genEccSignature result: success.');
    console.info('data = ' + data);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    console.error(`ecc failed: errCode: ${e.code}, message: ${e.message}`);
  }
}
```

**Specifying the DER Format and Converting It to the (r, s) Format**

1. Specify the SM2 signature parameters in DER format.
2. Call [genEccSignatureSpec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#geneccsignaturespec20) and pass in the DER-format data to convert it into SM2 signature data in the (r, s) format.

```
import { cryptoFramework } from '@kit.CryptoArchitectureKit';
import { BusinessError } from '@kit.BasicServicesKit';

function testSm2SignDataDerToRs() {
  try {
    let data =
      new Uint8Array([48, 69, 2, 33, 0, 216, 15, 76, 238, 158, 165, 108, 76, 72, 63, 115, 52, 255, 51, 149, 54, 224,
        179, 49, 225, 70, 36, 117, 88, 154, 154, 27, 194, 161, 3, 1, 115, 2, 32, 51, 9, 53, 55, 248, 82, 7, 159, 179,
        144, 57, 151, 195, 17, 31, 106, 123, 32, 139, 219, 6, 253, 62, 240, 181, 134, 214, 107, 27, 230, 175, 40]);
    let spec: cryptoFramework.EccSignatureSpec = cryptoFramework.SignatureUtils.genEccSignatureSpec(data);
    console.info('genEccSignatureSpec result: success.');
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    console.error(`ecc failed: errCode: ${e.code}, message: ${e.message}`);
  }
}
```
