---
title: "@security/no-unsafe-dsa"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-unsafe-dsa
fileName: ide_no-unsafe-dsa
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 安全规则@security"
updated: "2026-11-28 01:34:41"
---
# @security/no-unsafe-dsa

该规则禁止使用不安全的DSA签名算法，如DSA模数长度小于2048bit、摘要中使用不安全的SHA1哈希算法。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@security/no-unsafe-dsa": "error"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createSign('DSA3072|SHA256');
cryptoFramework.createVerify('DSA3072|SHA256');
```

#### 反例

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createSign('DSA1024|SHA256');
cryptoFramework.createVerify('DSA1024|SHA256');
```

#### 规则集

```
plugin:@security/recommended
plugin:@security/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
