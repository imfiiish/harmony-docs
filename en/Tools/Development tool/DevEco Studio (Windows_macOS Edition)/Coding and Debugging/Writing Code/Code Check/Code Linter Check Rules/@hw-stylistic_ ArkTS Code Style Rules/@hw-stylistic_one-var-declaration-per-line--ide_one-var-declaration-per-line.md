---
title: "@hw-stylistic/one-var-declaration-per-line"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_one-var-declaration-per-line
fileName: ide_one-var-declaration-per-line
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @hw-stylistic: ArkTS Code Style Rules"
updated: "2026-12-03 06:51:58"
---
# @hw-stylistic/one-var-declaration-per-line

Require newlines around variable declarations. Only one variable declaration is allowed per line. This rule only checks .ets files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/one-var-declaration-per-line": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
let a: string = 'hello';
let b: string = 'world';
a += 'my';
b += 'my';

const c: string = 'hello';
const d: string = 'world';

console.info(`a: ${a}, b: ${b}, c: ${c}, d: ${d}`);
```

#### Example of Incorrect Code

```
// Split 'const' declarations into multiple statements.
const a: string = 'hello', b: string = 'world';
```

#### Rule Set

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
