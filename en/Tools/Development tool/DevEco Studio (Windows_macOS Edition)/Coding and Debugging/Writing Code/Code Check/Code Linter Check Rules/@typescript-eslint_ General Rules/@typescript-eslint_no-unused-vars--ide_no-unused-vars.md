---
title: "@typescript-eslint/no-unused-vars"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-unused-vars
fileName: ide_no-unused-vars
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-unused-vars

Disallow unused variables.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-unused-vars": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-unused-vars](https://typescript-eslint.io/rules/no-unused-vars#options).

#### Example of Correct Code

```
const x = 10;
console.info(`${x}`);

((foo) => {
  return foo;
})();

const num = 50;
let myFunc1: () => number = () => num;
myFunc1 = () => setTimeout(() => {
  // myFunc is considered used.
  myFunc1();
}, num);
```

#### Example of Incorrect Code

```
const x = 10;

((foo) => {
  return 'hello';
})();

const num = 50;
const myFunc1: () => number = () => num;
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
