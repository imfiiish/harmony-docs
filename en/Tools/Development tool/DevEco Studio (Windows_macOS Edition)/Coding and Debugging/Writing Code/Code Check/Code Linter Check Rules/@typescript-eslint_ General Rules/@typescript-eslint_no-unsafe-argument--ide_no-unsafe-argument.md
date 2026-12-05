---
title: "@typescript-eslint/no-unsafe-argument"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-unsafe-argument
fileName: ide_no-unsafe-argument
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-unsafe-argument

Disallow calling a function with a value with type **any**.

This rule applies only to .js and .ts files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-unsafe-argument": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
declare function foo(arg1: string, arg2: number, arg3: string): void;

foo('a', Number.MAX_VALUE, 'b');

const tuple1 = ['a', Number.MAX_VALUE, 'b'] as const;
foo(...tuple1);

declare function bar(arg1: string, arg2: number, ...rest: readonly string[]): void;
const array: string[] = ['a'];
bar('a', Number.MAX_VALUE, ...array);

declare function baz(arg1: Readonly<Set<string>>, arg2: Readonly<Map<string, string>>): void;
baz(new Set<string>(), new Map<string, string>());
```

#### Example of Incorrect Code

```
declare function foo(arg1: string, arg2: number, arg3: string): void;

const anyTyped = Number.MAX_VALUE as any;
// The anyTyped variable is of the any type and cannot be passed in to the function as a parameter.
foo(...anyTyped);
// The anyTyped variable is of the any type and cannot be passed in to the function as a parameter.
foo(anyTyped, Number.MAX_VALUE, 'a');

const anyArray: any[] = [];
// The anyArray variable is an array of the any type. The array elements cannot be passed in to the function as parameters.
foo(...anyArray);

const tuple1 = ['a', anyTyped, 'b'] as const;
// The anyTyped variable is an array of the any type. The array elements cannot be passed in to the function as parameters.
foo(...tuple1);
```

#### Rule Set

```
plugin:@typescript-eslint/recommended
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
