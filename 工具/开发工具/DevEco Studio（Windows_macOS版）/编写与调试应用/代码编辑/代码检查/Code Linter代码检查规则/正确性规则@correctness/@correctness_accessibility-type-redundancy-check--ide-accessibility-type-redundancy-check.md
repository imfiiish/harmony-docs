---
title: "@correctness/accessibility-type-redundancy-check"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-accessibility-type-redundancy-check
fileName: ide-accessibility-type-redundancy-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 正确性规则@correctness"
updated: "2026-11-28 01:34:40"
---
# @correctness/accessibility-type-redundancy-check

在无障碍场景开发中，避免存在button、radio等冗余组件类型，否则可能导致冗余播放等问题。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@correctness/accessibility-type-redundancy-check": "suggestion"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
@Entry
@Component
struct AccessibilityTypeRedundancyPositive {
    build() {
        Column() {
            Button('提交')
                .accessibilityText('提交表单')
                .onClick(() => {})
        }
    }
}
```

#### 反例

```
@Entry
@Component
struct AccessibilityTypeRedundancyNegative {
    build() {
        Column() {
            Button()
                .accessibilityText('提交按钮')
                .onClick(() => {})
        }
    }
}
```

#### 规则集

```
plugin:@correctness/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
