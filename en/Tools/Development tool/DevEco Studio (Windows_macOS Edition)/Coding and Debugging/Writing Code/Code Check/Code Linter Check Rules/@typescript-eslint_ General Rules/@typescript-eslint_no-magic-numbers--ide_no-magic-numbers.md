---
title: "@typescript-eslint/no-magic-numbers"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-magic-numbers
fileName: ide_no-magic-numbers
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-magic-numbers

Disallow magic numbers.

Magic numbers are numbers that occur multiple times in code without an explicit meaning. They should preferably be replaced by named constants.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-magic-numbers": "warn"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-magic-numbers](https://typescript-eslint.io/rules/no-magic-numbers#options).

#### Example of Correct Code

```
const TAX = 0.25;
const dutyFreePrice = 100;
export const finalPrice = dutyFreePrice + dutyFreePrice * TAX;
```

#### Example of Incorrect Code

```
export const finalPrice = 100 + 100 * 0.25;

const data = ['foo', 'bar', 'baz'];
export const dataLast = data[2];
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
