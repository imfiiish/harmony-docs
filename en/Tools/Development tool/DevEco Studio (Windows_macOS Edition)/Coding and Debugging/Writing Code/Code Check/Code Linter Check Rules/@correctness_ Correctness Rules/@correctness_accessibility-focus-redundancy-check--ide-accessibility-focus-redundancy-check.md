---
title: "@correctness/accessibility-focus-redundancy-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-accessibility-focus-redundancy-check
fileName: ide-accessibility-focus-redundancy-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @correctness: Correctness Rules"
updated: "2026-12-03 06:51:51"
---
# @correctness/accessibility-focus-redundancy-check

Avoid redundant focusable components when implementing accessibility features.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@correctness/accessibility-focus-redundancy-check": "suggestion"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
@Entry
@Component
struct FocusRedundancyPositive {
    build() {
        Column() {
            Column() {
                Button('Submit')
                    .onClick(() => {})
            }
            .accessibilityGroup(true)
            .onClick(() => {})
        }
    }
}
```

#### Example of Incorrect Code

```
@Entry
@Component
struct FocusRedundancyNegative {
    build() {
        Column() {
            Column() {
                Button('Button 1')
                    .accessibilityText('Operation')
                    .onClick(() => {})

                Text('Text')
                    .accessibilityText('Description')

                Image($r('app.media.icon'))
                    .accessibilityText('Icon')
                    .onClick(() => {}) 
            }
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
