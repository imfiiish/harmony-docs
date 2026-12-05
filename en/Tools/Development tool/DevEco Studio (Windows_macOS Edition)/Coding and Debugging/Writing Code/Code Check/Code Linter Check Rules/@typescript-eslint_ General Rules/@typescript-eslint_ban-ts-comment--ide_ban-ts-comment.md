---
title: "@typescript-eslint/ban-ts-comment"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_ban-ts-comment
fileName: ide_ban-ts-comment
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:53"
---
# @typescript-eslint/ban-ts-comment

Disallow **@ts-<directive>** comments or require descriptions after directives.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/ban-ts-comment": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/ban-ts-comment](https://typescript-eslint.io/rules/ban-ts-comment/#options).

#### Example of Correct Code

```
console.log('hello');
```

#### Example of Incorrect Code

```
// @ts-expect-error
console.log('hello');

/* @ts-expect-error */
console.log('hello');
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
