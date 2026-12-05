---
title: "@typescript-eslint/no-extraneous-class"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-extraneous-class
fileName: ide_no-extraneous-class
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-extraneous-class

Disallow using classes as namespaces. For details, see [no-extraneous-class](https://typescript-eslint.io/rules/no-extraneous-class).

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-extraneous-class": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-extraneous-class](https://typescript-eslint.io/rules/no-extraneous-class/#options).

#### Example of Correct Code

```
export const version = 42;

export function isProduction() {
  return version === 'production'.length;
}

export function logHelloWorld() {
  console.log('Hello, world!');
}
```

#### Example of Incorrect Code

```
export class StaticConstants {
  public static readonly version = 'development'.length;

  public static isProduction() {
    return StaticConstants.version === 'production'.length;
  }
}

export class HelloWorldLogger {
  public constructor() {
    console.log('Hello, world!');
  }
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
