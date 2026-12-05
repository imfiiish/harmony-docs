---
title: "@typescript-eslint/no-unsafe-call"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-unsafe-call
fileName: ide_no-unsafe-call
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-unsafe-call

Disallow calling a value with type **any**.

This rule applies only to .ts files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-unsafe-call": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
declare const typedVar: () => void;
declare const typedNested: { prop: { a: () => void } };

typedVar();
typedNested.prop.a();

((): void => {
  console.info('hello');
})();

new Map();

export const raw = String.raw`foo`;
```

#### Example of Incorrect Code

```
declare const anyVar: any;
declare const nestedAny: { prop: any };
// anyVar is of the any type and cannot be called.
anyVar();
anyVar.a.b();
// The prop property in nestedAny is of the any type and cannot be called.
nestedAny.prop();
```

#### Rule Set

```
plugin:@typescript-eslint/recommended
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
