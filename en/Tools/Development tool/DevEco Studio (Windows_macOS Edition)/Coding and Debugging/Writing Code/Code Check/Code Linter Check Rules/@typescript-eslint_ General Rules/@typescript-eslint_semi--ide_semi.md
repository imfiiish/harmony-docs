---
title: "@typescript-eslint/semi"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_semi
fileName: ide_semi
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/semi

Require or disallow semicolons.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/semi": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/semi](https://eslint.org/docs/latest/rules/semi#options).

#### Example of Correct Code

```
export const name = 'ESLint';

export class Foo {
  public bar = '1';
}
```

#### Example of Incorrect Code

```
// By default, a semicolon (;) is required at the end of a statement.
export const name = 'ESLint'

export class Foo {
  // By default, a semicolon (;) is required at the end of a statement.
  public bar = '1'
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
