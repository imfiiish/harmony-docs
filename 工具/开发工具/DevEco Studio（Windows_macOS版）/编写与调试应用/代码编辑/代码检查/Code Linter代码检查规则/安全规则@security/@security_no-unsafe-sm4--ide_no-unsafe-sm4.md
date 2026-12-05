---
title: "@security/no-unsafe-sm4"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-unsafe-sm4
fileName: ide_no-unsafe-sm4
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 安全规则@security"
updated: "2026-11-28 01:34:48"
---
# @security/no-unsafe-sm4

此规则禁止不安全的SM4算法，如加密模式ECB。推荐使用SM4_CBC_PKCS5Padding等不同算法，详情参见：[对称加解密算法](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/aegis-encryption-and-decryption-symmetry-0000001861247310)。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@security/no-unsafe-sm4": "warn"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createKdf('SM4_128|CBC|PKCS7')
```

#### 反例

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createCipher('SM4_128|ECB|PKCS7')
```

#### 规则集

```
plugin:@security/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
