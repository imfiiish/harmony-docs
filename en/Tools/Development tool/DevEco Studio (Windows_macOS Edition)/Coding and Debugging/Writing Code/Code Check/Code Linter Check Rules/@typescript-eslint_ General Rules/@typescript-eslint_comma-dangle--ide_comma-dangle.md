---
title: "@typescript-eslint/comma-dangle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_comma-dangle
fileName: ide_comma-dangle
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:57"
---
# @typescript-eslint/comma-dangle

Require or disallow trailing commas (,).

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/comma-dangle": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/comma-dangle](https://eslint.style/rules/default/comma-dangle#options).

#### Example of Correct Code

```
// By default, trailing commas are not allowed.
interface MyType {
  bar: string;
  qux: string;
}

const foo: MyType = {
  bar: 'baz',
  qux: 'qux'
};

const arr = ['1', '2'];

export { foo, arr };
```

#### Example of Incorrect Code

```
interface MyType {
  bar: string;
  qux: string;
}

const foo: MyType = {
  bar: 'baz',
  qux: 'qux',
};

const arr = ['1', '2',];

export { foo, arr, };
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
