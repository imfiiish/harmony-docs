---
title: "@hw-stylistic/no-multi-spaces"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-multi-spaces
fileName: ide_no-multi-spaces
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @hw-stylistic: ArkTS Code Style Rules"
updated: "2026-12-03 06:51:57"
---
# @hw-stylistic/no-multi-spaces

Disallow multiple spaces unless they occur at the end of lines. This rule only checks .ets files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/no-multi-spaces": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
export const message: string = 'Hello World';
```

#### Example of Incorrect Code

```
// Multiple spaces found before 'message'.
// Multiple spaces found before 'string'.
// Multiple spaces found before '='.
// Multiple spaces found before 'Hello World'.
export const   message:  string  =  'Hello World';
```

#### Rule Set

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
