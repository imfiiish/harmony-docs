---
title: "prefer-const"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_prefer-const
fileName: ide_prefer-const
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:52:00"
---
# prefer-const

Require **const** declarations for variables that are never reassigned after declared.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "prefer-const": "error"
  }
}
```

#### Options

For details, see [eslint/prefer-const](https://eslint.org/docs/latest/rules/prefer-const#options).

#### Example of Correct Code

```
const a = 'hello';
console.log(a);
```

#### Example of Incorrect Code

```
// As variable a is not reassigned a value after it is declared, you are advised to use the const keyword to declare it.
let a = 'hello';
console.log(a);
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
