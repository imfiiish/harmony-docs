---
title: "@typescript-eslint/unbound-method"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_unbound-method
fileName: ide_unbound-method
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:52:00"
---
# @typescript-eslint/unbound-method

Enforce calling of unbound methods within their expected scope.

Class method functions do not preserve the class scope when passed as standalone variables ("unbound"). As such, **this** does not refer to the current class. To resolve this issue, you can use **this: void** or an arrow function.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/unbound-method": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/unbound-method](https://typescript-eslint.io/rules/unbound-method/#options).

#### Example of Correct Code

```
class MyClass {
  public logUnbound(): void {
    this.logUnbound();
  }

  public logBound = () => {
    this.logUnbound();
  };
}

const instance = new MyClass();

// logBound will always be bound with the correct scope
const logBound = instance.logBound;
logBound();
```

#### Example of Incorrect Code

```
class MyClass {
  public logUnbound(): void {
    this.logUnbound();
  }

  public logBound = () => {
    this.logUnbound();
  };
}

const instance = new MyClass();

// logBound will always be bound with the correct scope
const logUnbound = instance.logUnbound;
logUnbound();
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
