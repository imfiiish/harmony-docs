---
title: "@correctness/accessibility-label-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-accessibility-label-check
fileName: ide-accessibility-label-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @correctness: Correctness Rules"
updated: "2026-12-03 06:51:52"
---
# @correctness/accessibility-label-check

Use [accessibilityText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilitytext) to add accessibility text to components when implementing accessibility features.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@correctness/accessibility-label-check": "suggestion"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
@Entry
@Component
struct AccessibilityLabelPositive {
    build() {
        Column() {
            Text('Text')
                .width(60)
                .height(60)
                .accessibilityText('Back')
                .onClick(() => {})
        }
    }
}
```

#### Example of Incorrect Code

```
@Entry
@Component
struct AccessibilityLabelNegative {
    build() {
        Column() {
            Text()
                .width(60)
                .height(60)
                .backgroundColor(0xeaeaea)
                .onClick(() => {})
        }
    }
}
```

#### Rule Set

```
plugin:@correctness/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
