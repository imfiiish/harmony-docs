---
title: "@typescript-eslint/no-type-alias"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-type-alias
fileName: ide_no-type-alias
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-type-alias

Disallow type aliases.

This rule applies only to .js and .ts files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-type-alias": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/no-type-alias](https://typescript-eslint.io/rules/no-type-alias/#options).

#### Example of Correct Code

```
interface Person {
  readonly firstName: string;
  readonly lastName: string;
  readonly age: number;
}

export function addPerson(person: Person): Person {
  return person;
}
```

#### Example of Incorrect Code

```
// Type aliases are not allowed. You are advised to use interfaces instead.
type Person = {
  readonly firstName: string;
  readonly lastName: string;
  readonly age: number;
};

export function addPerson(person: Person): Person {
  return person;
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
