---
title: "@performance/high-frequency-log-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-high-frequency-log-check
fileName: ide-high-frequency-log-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/high-frequency-log-check

Avoid using HiLog in high-frequency functions. High-frequency functions include **onTouch**, **onItemDragMove**, **onDragMove**, **onMouse**, **onVisibleAreaChange**, **onAreaChange**, **onScroll** (deprecated), and **onWillScroll**.

Prioritize optimizations for time-consuming functions.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/high-frequency-log-check": "warn",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// Test.ets
@Entry
@Component
struct Index {
  build() {
    Column() {
      Scroll()
        .onWillScroll(() => {
          const TAG = 'onWillScroll';
        })
    }
  }
}
```

#### Example of Incorrect Code

```
// Test.ets
import hilog from '@ohos.hilog';

@Entry
@Component
struct Index {
  build() {
    Column() {
      Scroll()
        .onWillScroll(() => {
          // Avoid printing logs
          hilog.info(1001, 'Index', 'onWillScroll');
        })
    }
  }
}
```

#### Rule Set

```
plugin:@performance/recommended
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
