---
title: "@performance/dark-color-mode-check"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-dark-color-mode-check
fileName: ide-dark-color-mode-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 性能规则@performance"
updated: "2026-11-28 01:34:42"
---
# @performance/dark-color-mode-check

通过启用深色模式，可以进一步降低能耗。应用需要根据当前设备状态来适配深色模式。

- 在检查整个工程时，该规则才生效。
- code-linter.json5配置文件中的overrides和ignore字段对该规则不生效。
- 若想关闭该规则检查，可将code-linter.json5配置文件中rules字段设置为off。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@performance/dark-color-mode-check": "suggestion",
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
src
├── main  
│   ├── ets    
│   └── resources
│       └── dark    
│           └── element
│               └── color.json     
│           
├── mock
│   └── mock-config.json5
```

#### 反例

```
src
├── main  
│   ├── ets    
│   └── resources
│       └── dark    
│           └── element
│           
├── mock
│   └── mock-config.json5
```

#### 规则集

```
plugin:@performance/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
