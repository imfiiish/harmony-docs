---
title: "@typescript-eslint/no-for-in-array"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-for-in-array
fileName: ide_no-for-in-array
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-for-in-array

Disallow iterating over an array with a for-in loop.

This rule applies only to .js and .ts files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-for-in-array": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
declare const array: string[];

for (const value of array) {
  console.log(value);
}

array.forEach((value) => {
  console.log(value);
});
```

#### Example of Incorrect Code

```
declare const array: string[];

for (const i in array) {
  console.log(array[i]);
}

for (const i in array) {
  console.log(i, array[i]);
}
```

#### Rule Set

```
plugin:@typescript-eslint/recommended
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
