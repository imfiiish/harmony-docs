---
title: "@performance/start-window-icon-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-start-window-icon-check
fileName: ide-start-window-icon-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/start-window-icon-check

Disallow any splash screen icon with a resolution larger than 256 × 256. Prioritize modifying this icon in cold start response latency scenarios.

- This rule takes effect only during a comprehensive check of the entire project.
- This rule does not apply to the overrides and ignore fields in the code-linter.json5 configuration file.
- To disable this rule, set the rules field in the code-linter.json5 configuration file to off.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/start-window-icon-check": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

1. **startWindowIcon** is configured in the ability corresponding to **mainElement** in **entry/src/main/module.json5**.

2. The resolution of the image file in the **entry/src/main/resources/base/media** directory is less than or equal to 256 * 256.

#### Example of Incorrect Code

1. **startWindowIcon** is configured in the ability corresponding to **mainElement** in **entry/src/main/module.json5**.

2. The resolution of the image file in the **entry/src/main/resources/base/media** directory is greater than 256 * 256.

#### Rule Set

```
plugin:@performance/recommended
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
