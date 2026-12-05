---
title: "@typescript-eslint/no-non-null-assertion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-non-null-assertion
fileName: ide_no-non-null-assertion
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-non-null-assertion

Disallow non-null assertions using the **!** postfix operator.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-non-null-assertion": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
interface Example {
  property?: string;
}

declare const example: Example;
export const includesBaz = example.property?.includes('baz') ?? false;
```

#### Example of Incorrect Code

```
interface Example {
  property?: string;
}

declare const example: Example;
// Do not use "example.property!" to perform non-null assertion.
export const includesBaz = example.property!.includes('baz');
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
