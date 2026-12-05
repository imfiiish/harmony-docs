---
title: "@typescript-eslint/consistent-type-imports"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_consistent-type-imports
fileName: ide_consistent-type-imports
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:58"
---
# @typescript-eslint/consistent-type-imports

Enforce consistent usage of type imports.

This rule applies only to .js and .ts files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/consistent-type-imports": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/consistent-type-imports](https://typescript-eslint.io/rules/consistent-type-imports/#options).

#### Example of Correct Code

```
// By default, import type Foo from '...' is recommended.
import type { Foo } from 'Foo';
import type Bar from 'Bar';
export type T = Foo;
export const x: Bar = 1;
```

#### Example of Incorrect Code

```
// By default, import type Foo from '...' is recommended.
import { Foo } from 'Foo';
import Bar from 'Bar';
export type T = Foo;
export const x: Bar = 1;
```

#### Rule Set

```
plugin:@typescript-eslint/recommended
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
