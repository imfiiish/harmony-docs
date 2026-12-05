---
title: "@security/no-unsafe-dh"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-unsafe-dh
fileName: ide_no-unsafe-dh
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @security: Security Rules"
updated: "2026-12-03 06:51:54"
---
# @security/no-unsafe-dh

Disallow the use of the insecure Diffie-Hellman (DH) key exchange algorithm, for example, a modulus length less than 2048 bits.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@security/no-unsafe-dh": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createKeyAgreement('DH_modp3072');
```

#### Example of Incorrect Code

```
import cryptoFramework from '@ohos.security.cryptoFramework';
cryptoFramework.createKeyAgreement('DH_modp1536');
```

#### Rule Set

```
plugin:@security/recommended
plugin:@security/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
