---
title: "@deprecated"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arktsdoc-deprecated
fileName: ide-arktsdoc-deprecated
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > ArkTSDoc Generation > Standard Tags"
updated: "2026-12-03 06:51:44"
---
# @deprecated

Indicates that an identifier has been deprecated in the code.

#### Syntax

@deprecated [<some text>]

#### Example

You can use the **@deprecated** tag alone, or you can include some text that describes details about deprecated.

The following is an example of using the tag to identify old functions have been deprecated since version 2.0.

```
/**
 * @deprecated since version 2.0
 */
export function old() {}
```
