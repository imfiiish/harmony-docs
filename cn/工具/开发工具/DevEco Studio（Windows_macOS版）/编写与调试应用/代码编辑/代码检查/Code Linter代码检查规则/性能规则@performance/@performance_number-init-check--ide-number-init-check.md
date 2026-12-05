---
title: "@performance/number-init-check"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-number-init-check
fileName: ide-number-init-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 性能规则@performance"
updated: "2026-11-28 01:34:49"
---
# @performance/number-init-check

该规则将检查number是否正确使用。

根据[ArkTS高性能编程实践](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/arkts-high-performance-programming)，建议修改。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@performance/number-init-check": "suggestion",
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
let intNum = 1;
intNum = 2;
let floatNum = 1.3;
floatNum = 2.4;
```

#### 反例

```
let intNum = 1;
// intNum is declared as int. Avoid changing it to float.
intNum = 1.1; 
let floatNum = 1.3;
// floatNum is declared as float. Avoid changing it to int.
floatNum = 2;
```

#### 规则集

```
plugin:@performance/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
