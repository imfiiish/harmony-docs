---
title: "@security/no-commented-code"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-commented-code
fileName: ide_no-commented-code
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @security: Security Rules"
updated: "2026-12-03 06:51:51"
---
# @security/no-commented-code

Disallow commented-out code.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@security/no-commented-code": "warn"
  }
}
```

#### Options

This rule is not configurable.

#### Examples of Correct Code

```
// this is a comment
```

#### Examples of Incorrect Code

```
// console.log('info')
```

#### Rule Set

```
plugin:@security/recommended
plugin:@security/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
