---
title: "@typescript-eslint/no-misused-new"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-misused-new
fileName: ide_no-misused-new
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-misused-new

Enforce valid definition of **new** and **constructor**.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-misused-new": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
export declare class C {
  public name: string;

  public constructor();
}
```

#### Example of Incorrect Code

```
export declare class C {
  // Should be defined as constructor(): C.
  public new(): C;
}

export interface I {
  // Should not be defined as constructor.
  constructor(): void;
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
