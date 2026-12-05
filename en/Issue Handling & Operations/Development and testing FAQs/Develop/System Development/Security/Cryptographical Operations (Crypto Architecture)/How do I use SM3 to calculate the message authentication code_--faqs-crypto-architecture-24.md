---
title: "How do I use SM3 to calculate the message authentication code?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-crypto-architecture-24
fileName: faqs-crypto-architecture-24
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Cryptographical Operations (Crypto Architecture)"
updated: "2026-05-15 01:46:52"
---
# How do I use SM3 to calculate the message authentication code?

1. Call createMac() to create a Mac instance.
2. Call init() to initialize the Mac instance with the symmetric key.
3. Receive data and call update() to update the Mac instance. This step can be repeated.
4. Call doFinal() to generate an HMAC.
5. Convert the HMAC to a hexadecimal number.

Sample code:

```
import { cryptoFramework } from '@kit.CryptoArchitectureKit';
import { buffer } from '@kit.ArkTS';

@Entry
@Component
struct Hmac {
  @State message: string = 'Hello World';

  build() {
    Row() {
      Column() {
        Button('Use SM3 algorithm to calculate the message authentication code')
          .fontSize(20)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            getHmac('Key')
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}

// Convert understandable strings into byte streams
function stringToUint8Array(str: string) {
  let arr = new Uint8Array(str.length);
  for (let i = 0, j = str.length; i < j; ++i) {
    arr[i] = str.charCodeAt(i);
  }
  return arr;
}

async function getHmac(message:string){

  try {
    let macAlgName = 'SM3';
    let mac =cryptoFramework.createMac(macAlgName)
    let arr = stringToUint8Array('30a86dc9056c44cc05420fec269270214bbb6914954e871e83771c9810ac1db0')
    let KeyBlob: cryptoFramework.DataBlob = {data:arr};
    let symKeyGenerator = cryptoFramework.createSymKeyGenerator('HMAC');
    const  symKey=await symKeyGenerator.convertKey(KeyBlob);
    await mac.init(symKey)
    await mac.update({data:stringToUint8Array(message)});
    let macOutpt= await mac.doFinal();
    const res=buffer.from(macOutpt.data).toString('hex');
    console.log('Hmac---:'+res);
  }catch (err){
    console.log('err:'+err)
  }

}
```
