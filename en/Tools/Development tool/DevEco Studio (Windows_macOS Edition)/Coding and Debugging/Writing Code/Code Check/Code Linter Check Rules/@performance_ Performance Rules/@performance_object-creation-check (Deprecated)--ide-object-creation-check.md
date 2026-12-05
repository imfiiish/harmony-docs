---
title: "@performance/object-creation-check (Deprecated)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-object-creation-check
fileName: ide-object-creation-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/object-creation-check (Deprecated)

Use literals to create objects. This rule applies only to .ts files, but not .ets files. This rule is deprecated since 5.0.3.500.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/object-creation-check": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// Test.ts
// Create an array.
let arr: number[] = [];
// Create a common object.
let obj = {};          
// Create a regular expression object.
let reg = /../;
```

#### Example of Incorrect Code

```
// Test.ts
// Create an array.
let arr: number[] = new Array(); 
// Create a common object.
let obj = new Object();          
// Create a regular expression object.
let reg = new RegExp('..');
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
