---
title: "@performance/hp-arkts-no-use-any-export-current"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hp-arkts-no-use-any-export-current
fileName: ide-hp-arkts-no-use-any-export-current
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 性能规则@performance"
updated: "2026-11-28 01:34:48"
---
# @performance/hp-arkts-no-use-any-export-current

避免使用export * 导出当前module中定义的类型和数据。

冷启动完成时延场景下，建议优先修改。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkts-no-use-any-export-current": "warn",
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
export class User {
  id?: number;
  name?: string;
}
```

#### 反例

```
class User {
  id?: number;
  name?: string;
}
// 当前文件 User.ets
export * from './User';
// 当前文件 User.ets
export * as XX from './User';
```

#### 规则集

```
plugin:@performance/recommended
plugin:@performance/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
