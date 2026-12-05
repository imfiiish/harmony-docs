---
title: "@typescript-eslint/no-this-alias"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-this-alias
fileName: ide_no-this-alias
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-this-alias

Disallow assigning **this** to variables.

This rule applies only to .js and .ts files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-this-alias": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-this-alias](https://typescript-eslint.io/rules/no-this-alias/#options).

#### Example of Correct Code

```
const time = 1000;
export class CC {
  public doWork(): void {
    console.info('work');
  }

  public init(): void {
    setTimeout(function () {
      this.doWork();
    });
  }
}
```

#### Example of Incorrect Code

```
// this cannot be assigned to a variable.
const self = this;

setTimeout(function () {
  self.doWork();
});
```

#### Rule Set

```
plugin:@typescript-eslint/recommended
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
