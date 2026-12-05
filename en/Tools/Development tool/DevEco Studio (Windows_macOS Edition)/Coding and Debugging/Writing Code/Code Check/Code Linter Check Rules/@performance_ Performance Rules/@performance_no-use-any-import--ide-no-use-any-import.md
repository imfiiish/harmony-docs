---
title: "@performance/no-use-any-import"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-no-use-any-import
fileName: ide-no-use-any-import
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/no-use-any-import

Prefer explicit imports of required variables over **import** when importing modules via **import** statements to reduce the execution time of .ets files and avoid initialization of all exported variables in the file.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/no-use-any-import": "warn",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// Index.ets
import { hilog } from '@kit.PerformanceAnalysisKit';
import { One } from '../utils/Numbers'; // It is recommended to reference variables on demand
hilog.info(0x0000, 'testTag', '%{public}d', One); // Only the variable One is used here
// Numbers.ets
export const One: number = 1;
export const Two: number = 2;
```

#### Example of Incorrect Code

```
// Index.ets
import { hilog } from '@kit.PerformanceAnalysisKit';
import * as nm from '../utils/Numbers'; // The import * method is not recommended
hilog.info(0x0000, 'testTag', '%{public}d', nm.One); // Only the variable One is used here
// Numbers.ets
export const One: number = 1;
export const Two: number = 2;
```

#### Rule Set

```
plugin:@performance/recommended
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
