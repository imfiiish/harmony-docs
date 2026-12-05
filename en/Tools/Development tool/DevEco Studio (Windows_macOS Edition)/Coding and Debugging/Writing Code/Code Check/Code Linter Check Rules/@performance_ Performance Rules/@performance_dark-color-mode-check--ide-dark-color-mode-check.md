---
title: "@performance/dark-color-mode-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-dark-color-mode-check
fileName: ide-dark-color-mode-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:55"
---
# @performance/dark-color-mode-check

Enable dark mode adaptation to further reduce power consumption. Your app should adapt its UI based on the device's current theme settings.

- This rule takes effect only during a comprehensive check of the entire project.
- This rule does not apply to the overrides and ignore fields in the code-linter.json5 configuration file.
- To disable this rule, set the rules field in the code-linter.json5 configuration file to off.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/dark-color-mode-check": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
src
├── main  
│   ├── ets    
│   └── resources
│       └── dark    
│           └── element
│               └── color.json     
│           
├── mock
│   └── mock-config.json5
```

#### Example of Incorrect Code

```
src
├── main  
│   ├── ets    
│   └── resources
│       └── dark    
│           └── element
│           
├── mock
│   └── mock-config.json5
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
