---
title: "@returns"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arktsdoc-returns
fileName: ide-arktsdoc-returns
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > ArkTSDoc Generation > Standard Tags"
updated: "2026-12-03 06:51:46"
---
# @returns

Records the return value of a function.

#### Syntax

@returns [description]

#### Example

```
/**
 * Returns the sum of a and b
 * @param a
 * @param b
 * @returns Sum of a and b
 */
export function sum(a: number, b: number): number{
  return a + b;
}
```
