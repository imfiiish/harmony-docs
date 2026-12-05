---
title: "@correctness/accessibility-label-check"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-accessibility-label-check
fileName: ide-accessibility-label-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 正确性规则@correctness"
updated: "2026-11-28 01:34:32"
---
# @correctness/accessibility-label-check

在无障碍场景中，建议通过[accessibilityText](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilitytext)为控件添加无障碍文本信息。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@correctness/accessibility-label-check": "suggestion"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
@Entry
@Component
struct AccessibilityLabelPositive {
    build() {
        Column() {
            Text('文本')
                .width(60)
                .height(60)
                .accessibilityText('返回')
                .onClick(() => {})
        }
    }
}
```

#### 反例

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

#### 规则集

```
plugin:@correctness/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
