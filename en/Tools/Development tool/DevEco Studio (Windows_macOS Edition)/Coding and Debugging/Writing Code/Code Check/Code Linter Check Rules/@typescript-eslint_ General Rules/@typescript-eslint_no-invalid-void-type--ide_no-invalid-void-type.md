---
title: "@typescript-eslint/no-invalid-void-type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-invalid-void-type
fileName: ide_no-invalid-void-type
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-invalid-void-type

Disallow **void** type outside of generic or return types.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-invalid-void-type": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-invalid-void-type](https://typescript-eslint.io/rules/no-invalid-void-type/#options).

#### Example of Correct Code

```
export type NoOp = () => void;
export function noop(): void {
  console.info('noop');
}
export const trulyUndefined = void Number.MAX_VALUE;
export async function promiseMeSomething(): Promise<void> {
  return Promise.reject('value').catch(() => {
    console.error('error');
  });
}
export type StillVoid = void | never;
```

#### Example of Incorrect Code

```
// The void type is not allowed.
export type PossibleValues = string | number | void;
// The void type is not allowed.
export type MorePossibleValues = string | (string | void);

// The void type is not allowed.
export function logSomething(thing: void) {
  return thing;
}
export function printArg<T = void>(arg: T) {
  return arg;
}

export interface Interface {
  lambda: () => void;
  // The void type is not allowed.
  prop: void;
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
