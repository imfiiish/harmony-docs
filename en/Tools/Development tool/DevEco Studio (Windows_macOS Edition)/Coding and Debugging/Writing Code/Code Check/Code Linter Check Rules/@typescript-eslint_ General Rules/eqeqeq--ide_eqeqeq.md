---
title: "eqeqeq"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_eqeqeq
fileName: ide_eqeqeq
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:52:00"
---
# eqeqeq

Require the use of **===**and **!==**.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "eqeqeq": "error"
  }
}
```

#### Options

For details, see [eslint/eqeqeq](https://eslint.org/docs/latest/rules/eqeqeq#options).

#### Example of Correct Code

```
export function test(a: string, b: string) {
  return a === b;
}
```

#### Example of Incorrect Code

```
export function test(a: string, b: string) {
  // Expected '===' and instead saw '=='.
  return a == b;
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
