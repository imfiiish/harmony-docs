---
title: "@typescript-eslint/no-use-before-define"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-use-before-define
fileName: ide_no-use-before-define
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-use-before-define

Do not use variables before they are declared.

This rule applies only to .js and .ts files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-use-before-define": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-use-before-define](https://typescript-eslint.io/rules/no-use-before-define#options).

#### Example of Correct Code

```
const a = '10';
console.info(a);

function ff(): void {
  console.info('function');
}
ff();

const foo = '1';
export { foo };
```

#### Example of Incorrect Code

```
console.info(a);
const a = '10';

ff();
function ff(): void {
  console.info('function');
}

export { foo };
const foo = '1';
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
