---
title: "@typescript-eslint/adjacent-overload-signatures"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_adjacent-overload-signatures
fileName: ide_adjacent-overload-signatures
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:51"
---
# @typescript-eslint/adjacent-overload-signatures

It is recommended that function overload signatures be consecutive.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/adjacent-overload-signatures": "error",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
export declare function bar(): void;
export declare function foo(a: string): void;
export declare function foo(a: number, b: number): void;
export declare function foo(a: number, b: string, c?: string): void;
```

#### Example of Incorrect Code

```
export declare function foo(a: string): void;
export declare function bar(): void;
export declare function foo(a: number, b: number): void;
export declare function foo(a: number, b: string, c?: string): void;
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
