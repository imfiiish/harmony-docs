---
title: "Creating a TrustAnchor Object Array from a PKCS #12 File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/create-trustanchor-from-p12
fileName: create-trustanchor-from-p12
lang: en
section: "Guides and API references > Guides > System > Security > Device Certificate Kit > Certificate Framework"
updated: "2026-12-02 11:53:17"
---
# Creating a TrustAnchor Object Array from a PKCS #12 File

Construct a **TrustAnchor** object array from a PKCS #12 file during certificate chain validation.

#### How to Develop

1. Import the [certificate module](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert).
2. Based on the existing PKCS #12 file data, use [cert.createTrustAnchorsWithKeyStore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#certcreatetrustanchorswithkeystore12) to create an [X509TrustAnchor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#x509trustanchor11) object array and return the result.

```
import { cert } from '@kit.DeviceCertificateKit';
import { BusinessError } from '@kit.BasicServicesKit';

function test() {
  // ...
  try {
    cert.createTrustAnchorsWithKeyStore(p12Data, '123456').then((data) => {
      console.info('createTrustAnchorsWithKeyStore result: success, the num of result is :' + data.length);
    }).catch((err: BusinessError) => {
      console.error(`createTrustAnchorsWithKeyStore failed, errCode: ${err.code}, message: ${err.message}`);
    })
  } catch (error) {
    console.error(`createTrustAnchorsWithKeyStore failed, errCode: ${error.code}, message: ${error.message}`);
  }
}
```
