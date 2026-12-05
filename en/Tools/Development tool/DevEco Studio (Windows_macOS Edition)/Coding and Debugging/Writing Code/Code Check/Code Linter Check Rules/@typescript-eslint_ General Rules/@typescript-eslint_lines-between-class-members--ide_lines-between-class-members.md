---
title: "@typescript-eslint/lines-between-class-members"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_lines-between-class-members
fileName: ide_lines-between-class-members
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:58"
---
# @typescript-eslint/lines-between-class-members

Require or disallow an empty line between class members.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/lines-between-class-members": "error"
  }
}
```

#### Options

This rule has two options. The first option can be a string or an object, and the second option must be an object. For details, see [eslint/lines-between-class-members](https://eslint.org/docs/latest/rules/lines-between-class-members#options).

The second option supports configuring the **exceptAfterOverload** property, which indicates whether to skip checking for blank lines after overloaded class members. **exceptAfterOverload** is a Boolean value: when set to **true**, it means skipping the check; when set to **false**, it means not skipping the check. The default value is **true**.

Example:

```
"@typescript-eslint/lines-between-class-members": [
  "error",
  "always",
  {
    "exceptAfterOverload": true
  },
]
```

#### Example of Correct Code

```
// By default, an empty line is required between class members.
export class Foo {
  public baz() {
    console.info('baz');
  }

  public qux() {
    console.info('qux');
  }
}
```

#### Example of Incorrect Code

```
// By default, an empty line is required between class members.
export class Foo {
  public baz() {
    console.info('baz');
  }
  public qux() {
    console.info('qux');
  }
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
