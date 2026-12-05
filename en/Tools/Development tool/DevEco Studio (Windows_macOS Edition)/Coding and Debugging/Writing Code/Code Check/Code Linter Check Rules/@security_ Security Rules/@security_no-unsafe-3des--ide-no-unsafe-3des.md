---
title: "@security/no-unsafe-3des"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-no-unsafe-3des
fileName: ide-no-unsafe-3des
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @security: Security Rules"
updated: "2026-12-03 06:51:58"
---
# @security/no-unsafe-3des

Disallow the use of insecure 3DES encryption modes, such as 3DES|ECB. It is recommended that you use secure 3DES encryption modes, for example, 3DES|CBC. For details, see [3DES](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-encryption-decryption).

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@security/no-unsafe-3des": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createCipher('3DES|CBC');
```

#### Example of Incorrect Code

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createCipher('3DES|ECB');
```

#### Rule Set

```
plugin:@security/recommended
plugin:@security/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
