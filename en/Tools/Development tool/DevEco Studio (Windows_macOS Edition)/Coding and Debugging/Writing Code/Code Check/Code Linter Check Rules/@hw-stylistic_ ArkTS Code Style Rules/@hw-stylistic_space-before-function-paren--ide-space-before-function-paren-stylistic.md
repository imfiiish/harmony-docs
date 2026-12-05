---
title: "@hw-stylistic/space-before-function-paren"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-space-before-function-paren-stylistic
fileName: ide-space-before-function-paren-stylistic
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @hw-stylistic: ArkTS Code Style Rules"
updated: "2026-12-03 06:51:58"
---
# @hw-stylistic/space-before-function-paren

Disallow spacing between the function name and the open parenthesis ((). This rule only checks .ets files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/space-before-function-paren": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
function bar() {
  // doSomething
}
bar();
```

#### Example of Incorrect Code

```
// Unexpected space before function parentheses.
function bar () {
  // doSomething
}
// Unexpected space before function parentheses.
bar  ();
```

#### Rule Set

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
