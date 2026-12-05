---
title: "@typescript-eslint/typedef"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_typedef
fileName: ide_typedef
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:52:00"
---
# @typescript-eslint/typedef

Require type annotations in certain places.

For the check scope, see the **Options** section.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/typedef": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/typedef](https://typescript-eslint.io/rules/typedef/#options).

#### Example of Correct Code

```
export const text = 'text';
```

#### Example of Incorrect Code

```
// By default, no alarm is generated for this rule.
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
