---
title: "@cross-device-app-dev/touch-target-size"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_touch-target-size
fileName: ide_touch-target-size
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @cross-device-app-dev: Rules Oriented to One-time Development for Multi-device Deployment"
updated: "2026-12-03 06:51:57"
---
# @cross-device-app-dev/touch-target-size

Enforce a minimum size requirement on the **responseRegion** attribute.

The touch target for primary interactive elements or components should be at least 48 vp * 48 vp (recommended), and should not be less than 40 vp * 40 vp.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@cross-device-app-dev/touch-target-size": "warn"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text('message').responseRegion({width: 60, height: 60})
    }
  }
}
```

#### Example of Incorrect Code

```
@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text('message').responseRegion({width: 27, height: 40})
    }
  }
}
```

#### Rule Set

```
plugin:@cross-device-app-dev/recommended
plugin:@cross-device-app-dev/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
