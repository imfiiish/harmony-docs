---
title: "@typescript-eslint/explicit-function-return-type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_explicit-function-return-type
fileName: ide_explicit-function-return-type
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:58"
---
# @typescript-eslint/explicit-function-return-type

Require explicit return types on functions and class methods.

This rule applies only to .ts files. You can configure the options to check .ets files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/explicit-function-return-type": "error"
  }
}
```

#### Options

This rule supports the following options:

```
type Options = [
  {
    // Whether to ignore the check of .ets files. The default value is false, indicating that the .ets files are not checked.
    allowArkTS?: boolean
  }
]
```

Example:

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/explicit-function-return-type": ["error", { "allowArkTS": true }]
  }
}
```

For details, see [@typescript-eslint/explicit-function-return-type](https://typescript-eslint.io/rules/explicit-function-return-type/#options).

#### Example of Correct Code

```
// No return value should be expected (void)
function test(): void {
  return;
}

// A return value of type number
const fn = function (): number {
  return Number.MAX_VALUE;
};

// A return value of type string
const arrowFn = (): string => 'test';

class Test {
  // No return value should be expected (void)
  public method(): void {
    return;
  }
}

export { test, fn, arrowFn, Test };
```

#### Example of Incorrect Code

```
// Should indicate that no value is returned (void)
function test() {
  return;
}

// Should indicate that a number is returned
const fn = function () {
  return Number.MAX_VALUE;
};

// Should indicate that a string is returned
const arrowFn = () => 'test';

class Test {
  // Should indicate that no value is returned (void)
  public method() {
    return;
  }
}

export { test, fn, arrowFn, Test };
```

#### Rule Set

```
plugin:@typescript-eslint/recommended
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
