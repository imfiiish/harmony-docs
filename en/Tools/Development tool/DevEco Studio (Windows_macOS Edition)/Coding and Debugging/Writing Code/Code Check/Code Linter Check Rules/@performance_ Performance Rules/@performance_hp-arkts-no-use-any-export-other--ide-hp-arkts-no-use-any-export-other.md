---
title: "@performance/hp-arkts-no-use-any-export-other"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hp-arkts-no-use-any-export-other
fileName: ide-hp-arkts-no-use-any-export-other
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:58"
---
# @performance/hp-arkts-no-use-any-export-other

Avoid using **export** to export types and data defined in other modules.

In cold start delay scenarios, modify the code according to this rule whenever possible.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkts-no-use-any-export-other": "warn",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// Current file User.ets
// Export Product from the Product.ets file.
export { Product } from './Product';
class User {
  id?: number;
  name?: string;
}
```

#### Example of Incorrect Code

```
// Current file User.ets
// Export all members that can be exported from the Product.ets file.
export * from './Product';
// Export all members that can be exported from the Product.ets file.
export * as XX from './Product';
class User {
  id?: number;
  name?: string;
}
```

#### Rule Set

```
plugin:@performance/recommended
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
