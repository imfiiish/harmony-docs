---
title: "@typescript-eslint/no-array-constructor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-array-constructor
fileName: ide_no-array-constructor
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-array-constructor

Disallow generic **Array** constructors.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-array-constructor": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
const length = 500;
Array(length);

export const newArr: number[] = new Array(['1'].length);

export const arr = ['0', '1', '2'];

export const createArray = (array: string) => new Array(array.length);
```

#### Example of Incorrect Code

```
Array();

Array('0', '1', '2');

new Array('0', '1', '2');
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
