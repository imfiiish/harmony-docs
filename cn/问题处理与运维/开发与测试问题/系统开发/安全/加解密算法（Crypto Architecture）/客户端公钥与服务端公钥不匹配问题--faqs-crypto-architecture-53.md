---
title: "客户端公钥与服务端公钥不匹配问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-crypto-architecture-53
fileName: faqs-crypto-architecture-53
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 加解密算法（Crypto Architecture）"
updated: "2026-10-27 03:22:27"
---
# 客户端公钥与服务端公钥不匹配问题

#### 问题现象

服务端java语言，API生成的ed25519和x25519公钥长度是32字节，而客户端的公钥getEncoded之后长度为44字节，两者不匹配，如何解决该问题？

问题代码如下：

```
// x25519密钥对
let keyGenX25519 = cryptoFramework.createAsyKeyGenerator('X25519');
let keyPairX25519 = keyGenX25519.generateKeyPairSync();
// Ed25519密钥对
let keyGenEd25519 = cryptoFramework.createAsyKeyGenerator('Ed25519');
let keyPairEd25519 = keyGenEd25519.generateKeyPairSync();
// ed25519对x25519的公钥进行签名
let publicKeyX25519: Uint8Array = keyPairX25519.pubKey.getEncoded().data
```

#### 背景知识

[getEncoded()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cryptoframework#getencoded)方法返回编码后的公钥，类型是Uint8Array，其长度为44字节。

#### 解决方案

使用[getAsyKeySpec](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cryptoframework#getasykeyspec10)获取密钥参数，然后用[buffer.from](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-buffer#bufferfrom)根据密钥参数创建buffer对象，最后new Uint8Array()转换获取公钥。

代码如下：

```
import { cryptoFramework } from '@kit.CryptoArchitectureKit';
import { buffer } from '@kit.ArkTS';

@Entry
@Component
struct Index {
  build() {
    Row() {
      Button('公钥长度')
        .onClick(() => {
          // x25519密钥对
          let keyGenX25519 = cryptoFramework.createAsyKeyGenerator('X25519');
          let keyPairX25519 = keyGenX25519.generateKeyPairSync();
          // Ed25519密钥对
          let keyGenEd25519 = cryptoFramework.createAsyKeyGenerator('Ed25519');
          let keyPairEd25519 = keyGenEd25519.generateKeyPairSync();
          // 转换32字节的公钥
          let dd = keyPairEd25519.pubKey.getAsyKeySpec(cryptoFramework.AsyKeySpecItem.ED25519_PK_BN).toString(16); // 步骤一
          let cc = keyPairX25519.pubKey.getAsyKeySpec(cryptoFramework.AsyKeySpecItem.X25519_PK_BN).toString(16);
          let publicKeyEd25519: Uint8Array = new Uint8Array(buffer.from(dd, 'hex').buffer); // 步骤二
          let publicKeyX25519: Uint8Array = new Uint8Array(buffer.from(cc, 'hex').buffer);
          console.info('hm-->', publicKeyX25519.length, publicKeyEd25519.length);
        });
    }
    .height('80%')
  }
}
```

日志打印：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/pHfYu7NBSr60xdyGtpN2DA/zh-cn_image_0000002628769116.png?HW-CC-KV=V1&HW-CC-Date=20261205T121437Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1F2C3B1C9AE46B46CC09E7A60776FDF2C6986D29379F7537652FFF15922DB17)
