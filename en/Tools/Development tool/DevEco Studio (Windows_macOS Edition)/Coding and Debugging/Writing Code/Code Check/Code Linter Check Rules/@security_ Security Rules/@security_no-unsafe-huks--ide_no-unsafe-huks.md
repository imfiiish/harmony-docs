---
title: "@security/no-unsafe-huks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-unsafe-huks
fileName: ide_no-unsafe-huks
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @security: Security Rules"
updated: "2026-12-03 06:51:58"
---
# @security/no-unsafe-huks

Disallow the use of insecure ECB encryption mode, insecure hash algorithms MD5 and SHA1, and padding algorithms NONE and PKCS1-V1_5 in HUKS. The AES-GCM algorithm of HUKS is recommended.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@security/no-unsafe-huks": "warn"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import { huks } from '@kit.UniversalKeystoreKit';

let keyAlias: string = 'keyAlias';
let properties: Array<huks.HuksParam> = [
  {
    tag: huks.HuksTag.HUKS_TAG_ALGORITHM,
    value: huks.HuksKeyAlg.HUKS_ALG_ECC
  },
  {
    tag: huks.HuksTag.HUKS_TAG_KEY_SIZE,
    value: huks.HuksKeySize.HUKS_ECC_KEY_SIZE_256
  },
  {
    tag: huks.HuksTag.HUKS_TAG_PURPOSE,
    value:
    huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_SIGN |
      huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_VERIFY
  },
  {
    tag: huks.HuksTag.HUKS_TAG_BLOCK_MODE,
    value: huks.HuksCipherMode.HUKS_MODE_CBC
  },
  {
    tag: huks.HuksTag.HUKS_TAG_DIGEST,
    value: huks.HuksKeyDigest.HUKS_DIGEST_SHA256
  },
  {
    tag: huks.HuksTag.HUKS_TAG_PADDING,
    value: huks.HuksKeyPadding.HUKS_PADDING_PKCS7
  }
];
let options: huks.HuksOptions = {
  properties: properties
};
huks.generateKeyItem(keyAlias, options);
```

#### Example of Incorrect Code

```
import { huks } from '@kit.UniversalKeystoreKit';

let keyAlias: string = 'keyAlias';
let properties: Array<huks.HuksParam> = [
  {
    tag: huks.HuksTag.HUKS_TAG_ALGORITHM,
    value: huks.HuksKeyAlg.HUKS_ALG_ECC
  },
  {
    tag: huks.HuksTag.HUKS_TAG_KEY_SIZE,
    value: huks.HuksKeySize.HUKS_ECC_KEY_SIZE_256
  },
  {
    tag: huks.HuksTag.HUKS_TAG_PURPOSE,
    value:
    huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_SIGN |
      huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_VERIFY
  },
  {
    tag: huks.HuksTag.HUKS_TAG_BLOCK_MODE,
    value: huks.HuksCipherMode.HUKS_MODE_ECB
  },
  {
    tag: huks.HuksTag.HUKS_TAG_DIGEST,
    value: huks.HuksKeyDigest.HUKS_DIGEST_SHA1
  },
  {
    tag: huks.HuksTag.HUKS_TAG_PADDING,
    value: huks.HuksKeyPadding.HUKS_PADDING_NONE
  }
];
let options: huks.HuksOptions = {
  properties: properties
};
huks.generateKeyItem(keyAlias, options);
```

#### Rule Set

```
plugin:@security/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
