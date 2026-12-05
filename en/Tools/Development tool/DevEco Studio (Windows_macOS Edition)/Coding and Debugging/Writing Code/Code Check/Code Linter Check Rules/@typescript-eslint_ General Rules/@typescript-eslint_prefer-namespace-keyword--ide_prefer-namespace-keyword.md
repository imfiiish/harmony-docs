---
title: "@typescript-eslint/prefer-namespace-keyword"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_prefer-namespace-keyword
fileName: ide_prefer-namespace-keyword
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/prefer-namespace-keyword

Require using the **namespace** keyword over the **module** keyword to declare custom TypeScript modules.

This rule applies only to .js and .ts files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/prefer-namespace-keyword": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
export namespace Example {}
```

#### Example of Incorrect Code

```
export module Example {}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
