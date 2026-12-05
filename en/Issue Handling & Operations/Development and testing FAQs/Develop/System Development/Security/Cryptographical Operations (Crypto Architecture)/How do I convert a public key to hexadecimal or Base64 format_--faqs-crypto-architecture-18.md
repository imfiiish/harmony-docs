---
title: "How do I convert a public key to hexadecimal or Base64 format?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-crypto-architecture-18
fileName: faqs-crypto-architecture-18
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Cryptographical Operations (Crypto Architecture)"
updated: "2026-05-15 01:46:50"
---
# How do I convert a public key to hexadecimal or Base64 format?

Refer to the sample code below:

```
import { buffer, util } from '@kit.ArkTS';

@Entry
@Component
struct PubKeysConvert {
  build() {
    Column(){
      Button('Convert pubKey to hex').onClick(() => {
        let pubKeyData = 'Public key'
        let res = buffer.from(pubKeyData).toString('hex')
        console.info('Convert pubKey to hex',res)
      })
      Button('Convert pubKey to Base64').onClick(() => {
        let pubKeyUint8Array = new Uint8Array(buffer.from('Public key','utf-8').buffer)
        let res = new util.Base64Helper().encodeToStringSync(pubKeyUint8Array)
        console.info('Convert pubKey to Base64',res)
      })
    }
  }
}
```
