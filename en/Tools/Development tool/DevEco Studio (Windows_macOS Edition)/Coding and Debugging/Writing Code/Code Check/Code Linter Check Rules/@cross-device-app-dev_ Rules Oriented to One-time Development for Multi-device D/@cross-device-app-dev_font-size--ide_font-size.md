---
title: "@cross-device-app-dev/font-size"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_font-size
fileName: ide_font-size
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @cross-device-app-dev: Rules Oriented to One-time Development for Multi-device Deployment"
updated: "2026-12-03 06:51:54"
---
# @cross-device-app-dev/font-size

Enforce a font size of at least 8 fp for easy reading.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@cross-device-app-dev/font-size": "warn"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
const FONT_SIZE = 12;

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text('message').fontSize(12)
      Text('message').fontSize('12fp')
    }
  }
}
```

#### Example of Incorrect Code

```
const FONT_SIZE = 7;

@Entry
@Component
struct Index1 {
  build() {
    RelativeContainer() {
      Text('message').fontSize(FONT_SIZE)
      Text('message').fontSize('7fp')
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
