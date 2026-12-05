---
title: "@typescript-eslint/space-infix-ops"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_space-infix-ops
fileName: ide_space-infix-ops
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/space-infix-ops

Require spaces around operators.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/space-infix-ops": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/space-infix-ops](https://eslint.org/docs/latest/rules/space-infix-ops#options).

#### Example of Correct Code

```
declare const a: number;
declare const b: number;
export const c = a + b;
```

#### Example of Incorrect Code

```
declare const a: number;
declare const b: number;
export const c = a+b;
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
