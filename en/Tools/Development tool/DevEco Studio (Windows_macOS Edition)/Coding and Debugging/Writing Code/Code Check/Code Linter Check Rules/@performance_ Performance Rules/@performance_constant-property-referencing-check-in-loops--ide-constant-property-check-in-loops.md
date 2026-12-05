---
title: "@performance/constant-property-referencing-check-in-loops"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-constant-property-check-in-loops
fileName: ide-constant-property-check-in-loops
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:52"
---
# @performance/constant-property-referencing-check-in-loops

When there is a property access operation in a loop, if the return value of the property access does not change within that loop (in other words, the property is a constant), you are advised to extract the operation outside the loop to reduce the number of property accesses.

You are advised to modify the code to comply with the [ArkTS Performant Programming Practices](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/arkts-high-performance-programming).

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/constant-property-referencing-check-in-loops": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
class Time {
  static start: number = 0;
  static info: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
}
function getNum(num: number): number {
  /* Year has (12 * 29 =) 348 days at least */
  let total: number = 348;
  const info = Time.info[num- Time.start];  
  for (let index: number = 0x8000; index > 0x8; index >>= 1) {
    if ((info & index) != 0) {
      total++;
    }
  }
  return total;
}
```

#### Example of Incorrect Code

```
class Time {
  static start: number = 0;
  static info: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
}
function getNum(num: number): number {
  /* Year has (12 * 29 =) 348 days at least */
  let total: number = 348;
  for (let index: number = 0x8000; index > 0x8; index >>= 1) {
    // warning
    total += ((Time.info[num - Time.start] & index) !== 0) ? 1 : 0;
  }
  return total;
}
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
