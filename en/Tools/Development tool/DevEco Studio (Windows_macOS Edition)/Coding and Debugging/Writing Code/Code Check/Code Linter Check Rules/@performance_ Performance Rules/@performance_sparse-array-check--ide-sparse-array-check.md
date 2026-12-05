---
title: "@performance/sparse-array-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-sparse-array-check
fileName: ide-sparse-array-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/sparse-array-check

Avoid sparse arrays.

You are advised to modify the code to comply with the [ArkTS Performant Programming Practices](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/arkts-high-performance-programming).

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/sparse-array-check": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
let index = 3;
let result: number[] = [];
result[index] = 0;
```

#### Example of Incorrect Code

```
let count = 100000;
let arr1: number[] = new Array(count);
let arr2 = new Array<number>();
arr2[9999] = 0;
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
