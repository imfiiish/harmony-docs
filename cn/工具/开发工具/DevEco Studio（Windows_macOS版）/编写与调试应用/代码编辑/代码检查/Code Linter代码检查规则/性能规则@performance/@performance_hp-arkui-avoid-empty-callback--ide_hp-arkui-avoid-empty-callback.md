---
title: "@performance/hp-arkui-avoid-empty-callback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_hp-arkui-avoid-empty-callback
fileName: ide_hp-arkui-avoid-empty-callback
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 性能规则@performance"
updated: "2026-11-28 01:34:47"
---
# @performance/hp-arkui-avoid-empty-callback

避免设置空的系统回调监听。

根据ArkUI编程规范，建议修改。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkui-avoid-empty-callback": "suggestion",
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
@Component
struct MyComponent {
  doSomething() {
    //业务逻辑
  }

  build() {
    Button('Click', { type: ButtonType.Normal, stateEffect: true })
      .onClick(() => {
        this.doSomething()
      })
  }
}
```

#### 反例

```
@Component
struct MyComponent {
  build() {
    Button('Click', { type: ButtonType.Normal, stateEffect: true })
      .onClick(() => {
        // 无业务逻辑
      })
  }
}
```

#### 规则集

```
plugin:@performance/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
