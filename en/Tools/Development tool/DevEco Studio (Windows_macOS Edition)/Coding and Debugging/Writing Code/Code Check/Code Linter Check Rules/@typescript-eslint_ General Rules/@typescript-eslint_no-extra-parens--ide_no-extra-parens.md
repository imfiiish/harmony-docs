---
title: "@typescript-eslint/no-extra-parens"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-extra-parens
fileName: ide_no-extra-parens
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-extra-parens

Disallow unnecessary parentheses.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-extra-parens": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-extra-parens](https://eslint.org/docs/latest/rules/no-extra-parens#options).

#### Example of Correct Code

```
// By default, unnecessary parentheses are not allowed in any expression.
(0).toString();

const result = (() => {
  console.info('arrow function');
}) ? '1' : '2';

(/^a$/).test(result);
```

#### Example of Incorrect Code

```
// By default, unnecessary parentheses are not allowed in any expression.
const b = 10;
const c = 20;
export const a = (b * c);

export const d = (a * b) + c;

export const myType = typeof (a);
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
