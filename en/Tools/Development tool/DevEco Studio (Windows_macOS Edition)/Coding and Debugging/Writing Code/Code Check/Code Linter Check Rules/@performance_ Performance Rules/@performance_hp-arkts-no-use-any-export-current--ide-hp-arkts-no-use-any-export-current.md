---
title: "@performance/hp-arkts-no-use-any-export-current"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hp-arkts-no-use-any-export-current
fileName: ide-hp-arkts-no-use-any-export-current
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:58"
---
# @performance/hp-arkts-no-use-any-export-current

Avoid using export * to export the types and data defined in the current module.

In cold start delay scenarios, modify the code according to this rule whenever possible.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkts-no-use-any-export-current": "warn",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
export class User {
  id?: number;
  name?: string;
}
```

#### Example of Incorrect Code

```
class User {
  id?: number;
  name?: string;
}
// Current file User.ets
export * from './User';
// Current file User.ets
export * as XX from './User';
```

#### Rule Set

```
plugin:@performance/recommended
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
