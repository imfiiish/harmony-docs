---
title: "@performance/start-window-icon-check"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-start-window-icon-check
fileName: ide-start-window-icon-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 性能规则@performance"
updated: "2026-11-28 01:34:49"
---
# @performance/start-window-icon-check

启动页图标分辨率建议不超过256 * 256，[冷启动响应时延场景](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-application-cold-start-optimization#section5953164714132)下，建议优先修改该图标。

- 在检查整个工程时，该规则才生效。
- code-linter.json5配置文件中的overrides和ignore字段对该规则不生效。
- 若想关闭该规则检查，可将code-linter.json5配置文件中rules字段设置为off。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@performance/start-window-icon-check": "suggestion",
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

1、entry/src/main/module.json5中的mainElement对应的ability中配置了startWindowIcon

2、entry/src/main/resources/base/media目录下对应的图片文件分辨率小于等于256*256

#### 反例

1、entry/src/main/module.json5中的mainElement对应的ability中配置了startWindowIcon

2、entry/src/main/resources/base/media目录下对应的图片文件分辨率大于256*256

#### 规则集

```
plugin:@performance/recommended
plugin:@performance/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
