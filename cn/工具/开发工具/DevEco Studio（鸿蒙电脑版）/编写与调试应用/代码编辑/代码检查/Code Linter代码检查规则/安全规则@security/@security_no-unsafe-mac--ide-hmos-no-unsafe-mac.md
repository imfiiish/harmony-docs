---
title: "@security/no-unsafe-mac"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-no-unsafe-mac
fileName: ide-hmos-no-unsafe-mac
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 安全规则@security"
updated: "2026-11-28 01:36:17"
---
# @security/no-unsafe-mac

该规则禁止在MAC消息认证算法中使用不安全的哈希算法，例如SHA1。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@security/no-unsafe-mac": "warn"
  }
}
```

#### 选项

该规则无需配置额外选项。

#### 正例

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createMac('SHA256');

import { CryptoJS } from '@ohos/crypto-js';
CryptoJS.HmacSHA256('Message').toString();
```

#### 反例

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createMac('SHA1');

import { CryptoJS } from '@ohos/crypto-js';
CryptoJS.HmacSHA1('Message').toString();
```

#### 规则集

```
plugin:@security/recommended
plugin:@security/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
