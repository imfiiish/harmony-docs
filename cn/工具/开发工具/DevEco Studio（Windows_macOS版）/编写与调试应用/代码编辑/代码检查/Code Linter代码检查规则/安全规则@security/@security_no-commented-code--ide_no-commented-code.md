---
title: "@security/no-commented-code"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-commented-code
fileName: ide_no-commented-code
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 安全规则@security"
updated: "2026-11-28 01:34:28"
---
# @security/no-commented-code

不使用的代码段建议直接删除，不允许通过注释的方式保留。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@security/no-commented-code": "warn"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
// this is a comment
```

#### 反例

```
// console.log('info')
```

#### 规则集

```
plugin:@security/recommended
plugin:@security/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
