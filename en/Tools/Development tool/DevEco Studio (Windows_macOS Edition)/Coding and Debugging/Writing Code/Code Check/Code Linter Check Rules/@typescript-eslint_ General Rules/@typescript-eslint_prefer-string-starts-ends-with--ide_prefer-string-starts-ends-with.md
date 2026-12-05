---
title: "@typescript-eslint/prefer-string-starts-ends-with"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_prefer-string-starts-ends-with
fileName: ide_prefer-string-starts-ends-with
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/prefer-string-starts-ends-with

Enforce using **String#startsWith** and **String#endsWith** over other equivalent methods of checking substrings.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/prefer-string-starts-ends-with": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
declare const foo: string;

// starts with
foo.startsWith('bar');

// ends with
foo.endsWith('bar');
```

#### Example of Incorrect Code

```
declare const foo: string;
declare const index: number;
// starts with
foo[index] === 'b';
foo.charAt(index) === 'b';
foo.indexOf('bar') === index;
foo.slice(index) === 'bar';
foo.substring(index) === 'bar';
foo.match(/^bar/) !== null;
/^bar/.test(foo);

// ends with
foo[foo.length - index] === 'b';
foo.charAt(foo.length - index) === 'b';
foo.lastIndexOf('bar') === foo.length - index;
foo.slice(-index) === 'bar';
foo.substring(foo.length - index) === 'bar';
foo.match(/bar$/) !== null;
/bar$/.test(foo);
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
