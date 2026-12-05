---
title: "@hw-stylistic/array-bracket-spacing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_array-bracket-spacing
fileName: ide_array-bracket-spacing
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @hw-stylistic: ArkTS Code Style Rules"
updated: "2026-12-03 06:51:51"
---
# @hw-stylistic/array-bracket-spacing

Enforce no spaces inside array brackets. This rule only checks .ets files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/array-bracket-spacing": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
export const arr = ['a', 'b'];
```

#### Example of Incorrect Code

```
// There should be no space after '['.
// There should be no space before ']'.
export const arr = [ 'a', 'b' ];
```

#### Rule Set

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
