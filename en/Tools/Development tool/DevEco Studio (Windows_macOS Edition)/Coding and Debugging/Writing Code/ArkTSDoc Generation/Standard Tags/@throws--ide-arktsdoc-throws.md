---
title: "@throws"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arktsdoc-throws
fileName: ide-arktsdoc-throws
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > ArkTSDoc Generation > Standard Tags"
updated: "2026-12-03 06:51:47"
---
# @throws

Records errors that may be caused by functions. You can use the **@throws** tag multiple times in an ArkTSDoc comment.

#### Syntax

@throws description

#### Example

The following is an example of using the **@throws** tag with a description.

```
/**
 * @throws Will throw an error if the argument is null.
 */
export function bar(x: number) {
  throw new Error();
}
```
