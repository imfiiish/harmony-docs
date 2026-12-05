---
title: "@security/no-unsafe-hash"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-unsafe-hash
fileName: ide_no-unsafe-hash
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 安全规则@security"
updated: "2026-11-28 01:34:47"
---
# @security/no-unsafe-hash

该规则禁止使用不安全的哈希算法，例如MD5、SHA1。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@security/no-unsafe-hash": "error"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
//正例1
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createMd('SHA256');

//正例2
/**
 * 下载crypto-js依赖：ohpm install @ohos/crypto-js
 */
import { CryptoJS } from '@ohos/crypto-js';
CryptoJS.SHA256('Message').toString();
```

#### 反例

```
//反例1.1
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createMd('MD5');

//反例1.2
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createMd('SHA1');

//反例2.1
import { CryptoJS } from '@ohos/crypto-js';
CryptoJS.MD5('Message').toString();

//反例2.2
import { CryptoJS } from '@ohos/crypto-js';
CryptoJS.SHA1('Message').toString();
```

#### 规则集

```
plugin:@security/recommended
plugin:@security/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
