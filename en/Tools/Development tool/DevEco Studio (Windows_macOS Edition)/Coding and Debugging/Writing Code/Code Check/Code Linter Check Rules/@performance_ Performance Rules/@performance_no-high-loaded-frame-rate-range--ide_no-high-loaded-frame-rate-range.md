---
title: "@performance/no-high-loaded-frame-rate-range"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-high-loaded-frame-rate-range
fileName: ide_no-high-loaded-frame-rate-range
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/no-high-loaded-frame-rate-range

Disallow locking the frame rate at the maximum for operations.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/no-high-loaded-frame-rate-range": "warn",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import { displaySync } from '@kit.ArkGraphics2D';
let sync = displaySync.create();
sync.setExpectedFrameRateRange({
  expected: 60,
  min: 45,
  max: 60,
});
```

#### Example of Incorrect Code

```
import { displaySync } from '@kit.ArkGraphics2D';
let sync = displaySync.create();
sync.setExpectedFrameRateRange({
  expected: 120,
  min: 120,
  max: 120,
});
```

#### Rule Set

```
plugin:@performance/all
plugin:@performance/recommended
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
