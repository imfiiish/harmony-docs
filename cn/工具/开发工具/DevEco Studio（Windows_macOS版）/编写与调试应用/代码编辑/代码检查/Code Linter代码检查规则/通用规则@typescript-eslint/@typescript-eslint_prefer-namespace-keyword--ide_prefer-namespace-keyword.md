---
title: "@typescript-eslint/prefer-namespace-keyword"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_prefer-namespace-keyword
fileName: ide_prefer-namespace-keyword
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:49"
---
# @typescript-eslint/prefer-namespace-keyword

推荐使用“namespace”关键字而不是“module”关键字来声明一个自定义的 TypeScript 模块。

该规则仅支持对.js/.ts文件进行检查。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/prefer-namespace-keyword": "error"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
export namespace Example {}
```

#### 反例

```
export module Example {}
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
