---
title: "@correctness/redundant-dependency-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-redundant-dependency-check
fileName: ide-redundant-dependency-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @correctness: Correctness Rules"
updated: "2026-12-03 06:51:58"
---
# @correctness/redundant-dependency-check

Enforce removal of redundant dependency configurations to reduce loading and parsing time and improve code quality.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@correctness/redundant-dependency-check": "suggestion"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

1. Dependencies a, b, and c are declared in the **oh-package.json5** file under **entry**, and all of them are imported in **entry/src/main/ets**.

2. Dependencies a, b, and c are declared in the project-level **oh-package.json5** file, and all of them are imported across the project.

#### Example of Incorrect Code

1. Dependencies a, b, and c are declared in the **oh-package.json5** file under **entry**, but only dependencies a and b are imported in **entry/src/main/ets**.

2. Dependencies a, b, and c are declared in the project-level **oh-package.json5** file, but only dependencies a and b are imported across the project.

#### Rule Set

```
plugin:@correctness/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
