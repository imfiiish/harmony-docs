---
title: "@hw-stylistic/operator-linebreak"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_operator-linebreak
fileName: ide_operator-linebreak
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @hw-stylistic: ArkTS Code Style Rules"
updated: "2026-12-03 06:51:58"
---
# @hw-stylistic/operator-linebreak

Require linebreaks to be placed after the operator. This rule only checks .ets files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/operator-linebreak": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
export function test(n1: number, n2: number): void {
  if (n1 > n2) {
    console.info('hello');
  }

  if (n1 >
    n2) {
    console.info('hello');
  }
}
```

#### Example of Incorrect Code

```
export function test(n1: number, n2: number, n3: number): void {
  if (n1 > n2
    // '||' should be placed at the end of the line.
    || n1 < n3) {
    console.info('hello');
  }
}
```

#### Rule Set

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
