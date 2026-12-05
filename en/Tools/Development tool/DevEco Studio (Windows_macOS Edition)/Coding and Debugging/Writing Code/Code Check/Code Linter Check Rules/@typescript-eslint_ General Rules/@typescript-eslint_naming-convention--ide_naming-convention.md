---
title: "@typescript-eslint/naming-convention"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_naming-convention
fileName: ide_naming-convention
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/naming-convention

Enforce naming conventions for everything across a codebase.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/naming-convention": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/naming-convention](https://typescript-eslint.io/rules/naming-convention/#options).

#### Example of Correct Code

```
// By default, class names follow the UpperCamelCase naming convention, while function names follow the lowerCamelCase naming convention.
export class Bar {
  public meth() {
    console.info('method');
  }
}

export function foo() {
  console.info('function');
}
```

#### Example of Incorrect Code

```
// By default, class names follow the UpperCamelCase naming convention, while function names follow the lowerCamelCase naming convention.
export class bar {
  public Meth() {
    console.info('method');
  }
}

export function Foo() {
  console.info('function');
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
