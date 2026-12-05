---
title: "@correctness/accessibility-status-missing-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-accessibility-status-missing-check
fileName: ide-accessibility-status-missing-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @correctness: Correctness Rules"
updated: "2026-12-03 06:51:52"
---
# @correctness/accessibility-status-missing-check

Use [accessibilityRole](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilityrole18) to declare the type of a component such as a button or an input box when implementing accessibility features.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@correctness/accessibility-status-missing-check": "suggestion"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
@Entry
@Component
struct AccessibilityStatusMissingPositive {
    build() {
        Column() {
            Column()
                .width(100)
                .height(60)
                .backgroundColor(0xf0f0f0)
                .accessibilityRole(AccessibilityRoleType.BUTTON)
                .onClick(() => {})
		}
	}
}
```

#### Example of Incorrect Code

```
@Entry
@Component
struct AccessibilityStatusMissingNegative {
    build() {
        Column() {
            Column()
                .width(100)
                .height(60)
                .backgroundColor(0xf0f0f0)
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
