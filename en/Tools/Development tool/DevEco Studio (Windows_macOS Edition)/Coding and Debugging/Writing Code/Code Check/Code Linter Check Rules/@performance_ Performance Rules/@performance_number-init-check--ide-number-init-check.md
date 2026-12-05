---
title: "@performance/number-init-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-number-init-check
fileName: ide-number-init-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/number-init-check

Enforce correct use of numbers.

You are advised to modify the code to comply with the [ArkTS Performant Programming Practices](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/arkts-high-performance-programming).

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/number-init-check": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
let intNum = 1;
intNum = 2;
let floatNum = 1.3;
floatNum = 2.4;
```

#### Example of Incorrect Code

```
let intNum = 1;
// intNum is declared as int. Avoid changing it to float.
intNum = 1.1; 
let floatNum = 1.3;
// floatNum is declared as float. Avoid changing it to int.
floatNum = 2;
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
