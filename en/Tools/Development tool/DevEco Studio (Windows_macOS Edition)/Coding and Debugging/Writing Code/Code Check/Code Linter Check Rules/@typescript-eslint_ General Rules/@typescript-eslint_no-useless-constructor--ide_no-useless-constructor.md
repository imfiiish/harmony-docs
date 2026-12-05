---
title: "@typescript-eslint/no-useless-constructor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-useless-constructor
fileName: ide_no-useless-constructor
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-useless-constructor

Disallow unnecessary constructors.

Unnecessary constructors include empty constructors or one that simply delegates into its parent class.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-useless-constructor": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
class A {
  public name: string = 'hello';
}

export class B {
  public name: string = 'name';

  public constructor() {
    console.info('hello');
  }
}

export class C extends A {
  public constructor() {
    super();
    console.info('hello');
  }
}
```

#### Example of Incorrect Code

```
class A {
  public name: string = 'name';

  constructor() {

  }
}

export class B extends A {
  public name: string = 'name';

  constructor() {
    super();
  }
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
