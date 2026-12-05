---
title: "@hw-stylistic/comma-spacing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-comma-spacing-stylistic
fileName: ide-comma-spacing-stylistic
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @hw-stylistic: ArkTS Code Style Rules"
updated: "2026-12-03 06:51:52"
---
# @hw-stylistic/comma-spacing

Enforce adding a space after a comma (,) and not before it for array elements and multiple arguments in a function. This rule only checks .ets files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/comma-spacing": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
export {bar, arr};

function bar(param1: string, param2: string) {
  return [param1, param2];
}
const arr = ['s1', 's2', 's3', 's4'];
```

#### Example of Incorrect Code

```
export {arr};
// A space is required after ','.
// There should be no space before ','.
const arr = ['s1' ,'s2' ,'s3'];
```

#### Rule Set

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
