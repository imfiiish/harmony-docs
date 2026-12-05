---
title: "@security/no-unsafe-sm2-key"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-unsafe-sm2-key
fileName: ide_no-unsafe-sm2-key
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @security: Security Rules"
updated: "2026-12-03 06:51:58"
---
# @security/no-unsafe-sm2-key

Disallow the use of insecure SM2 asymmetric key algorithms. You are advised to use the SM2_256|SHA256 algorithm and RSA algorithm. For details, see [Asymmetric Key Encryption and Decryption Algorithm Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-sign-sig-verify-overview).

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@security/no-unsafe-sm2-key": "warn"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createAsyKeyGenerator('SM2_256|SHA256')
```

#### Example of Incorrect Code

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createAsyKeyGenerator('SM2|SHA256')
```

#### Rule Set

```
plugin:@security/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
