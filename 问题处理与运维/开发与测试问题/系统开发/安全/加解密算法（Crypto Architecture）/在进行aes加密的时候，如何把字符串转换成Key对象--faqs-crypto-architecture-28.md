---
title: "在进行aes加密的时候，如何把字符串转换成Key对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-crypto-architecture-28
fileName: faqs-crypto-architecture-28
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 加解密算法（Crypto Architecture）"
updated: "2026-10-27 03:22:22"
---
# 在进行aes加密的时候，如何把字符串转换成Key对象

可参考如下代码：

```
import { buffer, util } from '@kit.ArkTS';
import { cryptoFramework } from '@kit.CryptoArchitectureKit';

@Entry
@Component
struct GetKey {
  // Convert string to byte stream
  stringToUint8Array(str: string) {
    return new Uint8Array(buffer.from(str, 'utf-8').buffer);
  }

  // Import key
  async getKey() {
    let symAlgName = 'AES128';
    let symKeyGenerator = cryptoFramework.createSymKeyGenerator(symAlgName);
    let dataUint8Array = this.stringToUint8Array('294A2561FEFDF08D');
    let keyBlob: cryptoFramework.DataBlob = { data: dataUint8Array };
    console.info('keyBlob', JSON.stringify(keyBlob))
    let symKey = await symKeyGenerator.convertKey(keyBlob);
    return symKey;
  }

  build() {
    Column({ space: 10 }) {
      Button('aes加密时,字符串转换成Key对象')
        .onClick(() => {
          this.getKey();
        })
    }
    .alignItems(HorizontalAlign.Center)
    .height('100%')
    .width('100%')
  }
}
```
