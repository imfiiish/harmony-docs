---
title: "@typescript-eslint/no-unused-expressions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-unused-expressions
fileName: ide_no-unused-expressions
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-unused-expressions

Disallow unused expressions.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-unused-expressions": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-unused-expressions](https://typescript-eslint.io/rules/no-unused-expressions#options).

#### Example of Correct Code

```
export const v1 = Number.MAX_VALUE;

if ('hello'.length === v1) {
  console.info('hello');
}

{
  const v2 = '0';
  console.info(v2);
}
```

#### Example of Incorrect Code

```
Number.MAX_VALUE;

if ('0') '0';

{'0';}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
