---
title: "公钥数据格式转换常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/crypto-architecture-kit-faq-0001
fileName: crypto-architecture-kit-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 加解密算法（Crypto Architecture） > 常见问题"
updated: "2026-10-27 03:22:31"
---
# 公钥数据格式转换常见问题

**Q：如何将公钥转为十六进制或者base64进制数据？**

**A**：公钥转为十六进制或Base64编码数据，参考代码如下：

```
import { buffer, util } from '@kit.ArkTS';

@Entry
@Component
struct PubKeysConvert {
  build() {
    Column(){
      Button('公钥转十六进制').onClick(() => {
        let pubKeyData = '公钥'
        let res = buffer.from(pubKeyData).toString('hex')
        console.info('公钥转十六进制',res)
      })
      Button('公钥转base64').onClick(() => {
        let pubKeyUint8Array = new Uint8Array(buffer.from('公钥','utf-8').buffer)
        let res = new util.Base64Helper().encodeToStringSync(pubKeyUint8Array)
        console.info('公钥转base64',res)
      })
    }
  }
}
```
