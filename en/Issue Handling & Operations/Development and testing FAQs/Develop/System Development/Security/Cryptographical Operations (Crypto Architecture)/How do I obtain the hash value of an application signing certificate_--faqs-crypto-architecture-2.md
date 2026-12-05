---
title: "How do I obtain the hash value of an application signing certificate?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-crypto-architecture-2
fileName: faqs-crypto-architecture-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Cryptographical Operations (Crypto Architecture)"
updated: "2026-05-15 01:46:47"
---
# How do I obtain the hash value of an application signing certificate?

- signatureInfo.fingerprint is the SHA-256 hash of the application signing certificate (.cer file). Currently, the fingerprint of the application can be obtained. The sample code is as follows:
  ```
  import { bundleManager } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_SIGNATURE_INFO;
  try {
    bundleManager.getBundleInfoForSelf(bundleFlags).then((data) => {
      hilog.info(0x0000, 'testTag', 'getBundleInfoForSelf successfully. Data: %{public}s', JSON.stringify(data));
      //In the data, you can obtain the signtureInfo, which is the signature certificate information of the application
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'testTag', 'getBundleInfoForSelf failed. Cause: %{public}s', err.message);
    });
  } catch (err) {
    let message = (err as BusinessError).message;
    hilog.error(0x0000, 'testTag', 'getBundleInfoForSelf failed: %{public}s', message);
  }
  ```

- You can use the hash algorithm of the encryption and decryption framework. Currently, SHA1, SHA224, SHA256, SHA384, SHA512, and MD5 are supported. The sample code is as follows:
  ```
  import { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hash } from '@kit.CoreFileKit';
  
  let context = AppStorage.get("context") as common.UIAbilityContext;
  let pathDir = context.filesDir;
  
  let filePath = pathDir + "/test.txt";
  hash.hash(filePath, "sha256").then((str: string) => {
    console.info("calculate file hash succeed:" + str);
  }).catch((err: BusinessError) => {
    console.error("calculate file hash failed with error message: " + err.message + ", error code: " + err.code);
  });
  ```

**Reference**

[SignatureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-bundleinfo#signatureinfo)

[@ohos.file.hash (File Hash Processing)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-hash)
