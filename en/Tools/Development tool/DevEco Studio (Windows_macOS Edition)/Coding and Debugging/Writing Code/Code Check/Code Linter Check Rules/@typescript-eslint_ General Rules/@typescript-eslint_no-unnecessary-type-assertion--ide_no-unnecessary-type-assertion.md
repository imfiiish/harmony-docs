---
title: "@typescript-eslint/no-unnecessary-type-assertion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-unnecessary-type-assertion
fileName: ide_no-unnecessary-type-assertion
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-unnecessary-type-assertion

Disallow type assertions that do not change the type of an expression.

Such type assertions are considered unnecessary.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-unnecessary-type-assertion": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-unnecessary-type-assertion](https://typescript-eslint.io/rules/no-unnecessary-type-assertion/#options).

#### Example of Correct Code

```
const num = 3;
export const foo2 = num as number;
export const foo3 = 'foo' as string;
```

#### Example of Incorrect Code

```
const num = 3;
export const foo = num;
export const bar = foo!;
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
