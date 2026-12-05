---
title: "@correctness/accessibility-focus-redundancy-check"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-accessibility-focus-redundancy-check
fileName: ide-accessibility-focus-redundancy-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 正确性规则@correctness"
updated: "2026-11-28 01:34:28"
---
# @correctness/accessibility-focus-redundancy-check

在无障碍场景开发中，避免控件焦点冗余。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@correctness/accessibility-focus-redundancy-check": "suggestion"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
@Entry
@Component
struct FocusRedundancyPositive {
    build() {
        Column() {
            Column() {
                Button('提交')
                    .onClick(() => {})
            }
            .accessibilityGroup(true)
            .onClick(() => {})
        }
    }
}
```

#### 反例

```
@Entry
@Component
struct FocusRedundancyNegative {
    build() {
        Column() {
            Column() {
                Button('按钮1')
                    .accessibilityText('操作')
                    .onClick(() => {})

                Text('文本')
                    .accessibilityText('说明文字')

                Image($r('app.media.icon'))
                    .accessibilityText('图标')
                    .onClick(() => {}) 
            }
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
