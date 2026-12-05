---
title: "@hw-stylistic/quotes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-quotes-stylistic
fileName: ide-quotes-stylistic
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @hw-stylistic: ArkTS Code Style Rules"
updated: "2026-12-03 06:51:58"
---
# @hw-stylistic/quotes

Enforce the use of single quotation marks for strings. This rule only checks .ets files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/quotes": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
export {a, b};

const a = 'hello';
const b = `hello`;
```

#### Example of Incorrect Code

```
// Strings must use single quotes.
export const a = "hello";
```

#### Rule Set

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
