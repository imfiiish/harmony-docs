---
title: "@typescript-eslint/prefer-readonly-parameter-types"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_prefer-readonly-parameter-types
fileName: ide_prefer-readonly-parameter-types
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/prefer-readonly-parameter-types

Require function parameters to be typed as read-only to prevent unintended side effects from parameter mutation. For details, see [prefer-readonly-parameter-types](https://typescript-eslint.io/rules/prefer-readonly-parameter-types).

This rule is quite strict, and you can decide whether to fix the warnings.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/prefer-readonly-parameter-types": "warn"
  }
}
```

#### Options

For details, see [@typescript-eslint/prefer-readonly-parameter-types](https://typescript-eslint.io/rules/prefer-readonly-parameter-types/#options).

#### Example of Correct Code

```
const index = 0;
export function array1(arg: readonly string[]): void {
  console.info(`${arg[index]}`);
}

export function array2(arg: readonly (readonly string[])[]): void {
  console.info(`${arg[index][index]}`);
}
export function array3(arg: readonly [string, number]): void {
  console.info(`${arg[index][index]}`);
}

export function array4(arg: readonly [readonly string[], number]): void {
  console.info(`${arg[index][index]}`);
}

export function primitive1(arg: string): void {
  console.info(`${arg}`);
}

export function primitive2(arg: number): void {
  console.info(`${arg}`);
}

export function primitive3(arg: boolean): void {
  console.info(`${arg}`);
}

export function primitive5(arg: null): void {
  console.info(`${arg}`);
}

export function primitive6(arg: undefined): void {
  console.info(`${arg}`);
}
```

#### Example of Incorrect Code

```
const index = 0;
export function array1(arg: string[]): void {
  console.info(`${arg[index]}`);
}

export function array2(arg: (string[])[]): void {
  console.info(`${arg[index][index]}`);
}
export function array3(arg: [string, number]): void {
  console.info(`${arg[index][index]}`);
}

export function array4(arg: [string[], number]): void {
  console.info(`${arg[index][index]}`);
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
