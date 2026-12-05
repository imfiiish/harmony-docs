---
title: "@typescript-eslint/prefer-nullish-coalescing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_prefer-nullish-coalescing
fileName: ide_prefer-nullish-coalescing
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/prefer-nullish-coalescing

Enforce using the nullish coalescing operator (??) instead of logical operators.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/prefer-nullish-coalescing": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/prefer-nullish-coalescing](https://typescript-eslint.io/rules/prefer-nullish-coalescing#options).

#### Example of Correct Code

```
function getText1(): string | undefined {
  return 'bar';
}

function getText2(): string | null {
  return 'bar';
}

const foo1: string | undefined = getText1();
export const v1 = foo1 ?? 'a string';

const foo2: string | null = getText2();
export const v2 = foo2 ?? 'a string';
```

#### Example of Incorrect Code

```
declare const a: string | null;
declare const b: string | null;

export const c = a || b;
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
