---
title: "@typescript-eslint/space-before-function-paren"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_space-before-function-paren
fileName: ide_space-before-function-paren
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/space-before-function-paren

Enforce consistent spacing before a function name and opening parenthesis.

- By default, this rule requires a space between a function name and opening parenthesis. For any adjustments, see Options.
- This rule is recommended for checking .ts files. To check .ets files, consider using @hw-stylistic/space-before-function-paren.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/space-before-function-paren": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/space-before-function-paren](https://eslint.org/docs/latest/rules/space-before-function-paren#options).

#### Example of Correct Code

```
// By default, a space is required between foo and (.
export function foo () {
  // ...
}
```

#### Example of Incorrect Code

```
// By default, a space is required between foo and (.
export function foo() {
  // ...
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
