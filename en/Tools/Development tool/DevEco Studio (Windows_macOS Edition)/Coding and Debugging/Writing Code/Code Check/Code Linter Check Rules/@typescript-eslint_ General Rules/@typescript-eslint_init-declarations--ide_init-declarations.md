---
title: "@typescript-eslint/init-declarations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_init-declarations
fileName: ide_init-declarations
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:58"
---
# @typescript-eslint/init-declarations

Require or disallow initialization in variable declarations.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/init-declarations": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/init-declarations](https://eslint.org/docs/latest/rules/init-declarations#options).

#### Example of Correct Code

```
// By default, the variable must be initialized at the time of declaration.
export function foo() {
  console.info('hello');
}

export const bar = 1;
export const qux = 3;
```

#### Example of Incorrect Code

```
// By default, the variable must be initialized at the time of declaration.
export function foo() {
  console.info('hello');
}

export let bar: string;
export let qux: number;
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
