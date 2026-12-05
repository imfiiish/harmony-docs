---
title: "@hw-stylistic/brace-style"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-brace-style-stylistic
fileName: ide-brace-style-stylistic
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @hw-stylistic: ArkTS Code Style Rules"
updated: "2026-12-03 06:51:52"
---
# @hw-stylistic/brace-style

Require the opening brace of a block to be placed on the same line as its corresponding statement or declaration. This rule only checks .ets files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/brace-style": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
try {
  // doSomething
} catch (e) {
  // doSomething
} finally {
  // doSomething
}
```

#### Example of Incorrect Code

```
try
// Opening curly brace does not appear on the same line as statement before.
{

// Closing curly brace does not appear on the same line as statement after.
}
catch (e)
// Opening curly brace does not appear on the same line as statement before.
{

// Closing curly brace does not appear on the same line as statement after.
}
finally
// Opening curly brace does not appear on the same line as statement before.
{

}
```

#### Rule Set

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
