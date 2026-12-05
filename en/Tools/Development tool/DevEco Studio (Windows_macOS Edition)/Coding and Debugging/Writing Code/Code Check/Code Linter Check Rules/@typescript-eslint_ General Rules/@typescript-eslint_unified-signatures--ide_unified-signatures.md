---
title: "@typescript-eslint/unified-signatures"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_unified-signatures
fileName: ide_unified-signatures
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:52:00"
---
# @typescript-eslint/unified-signatures

Disallow two overloads that could be unified into one with a union parameter (|), an optional parameter (?), or a rest parameter (...).

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/unified-signatures": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/unified-signatures](https://typescript-eslint.io/rules/unified-signatures/#options).

#### Example of Correct Code

```
export declare function x(a: number | string): void;
export declare function y(...a: readonly number[]): void;
```

#### Example of Incorrect Code

```
export declare function x(a: number): void;
export declare function x(a: string): void;

export declare function y(): void;
export declare function y(...a: readonly number[]): void;
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
