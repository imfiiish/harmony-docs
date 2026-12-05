---
title: "@security/no-unsafe-ecdh"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-unsafe-ecdh
fileName: ide_no-unsafe-ecdh
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @security: Security Rules"
updated: "2026-12-03 06:51:58"
---
# @security/no-unsafe-ecdh

Disallow the use of insecure ECC asymmetric key types. The ECC256 algorithm is recommended.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@security/no-unsafe-ecdh": "warn"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createAsyKeyGenerator('ECC256');
```

#### Example of Incorrect Code

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createAsyKeyGenerator('ECC');
```

#### Rule Set

```
plugin:@security/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
