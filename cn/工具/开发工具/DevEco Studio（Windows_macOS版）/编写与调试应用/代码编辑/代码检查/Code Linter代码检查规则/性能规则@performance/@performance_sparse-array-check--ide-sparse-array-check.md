---
title: "@performance/sparse-array-check"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-sparse-array-check
fileName: ide-sparse-array-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 性能规则@performance"
updated: "2026-11-28 01:34:49"
---
# @performance/sparse-array-check

建议避免使用稀疏数组。

根据[ArkTS高性能编程实践](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/arkts-high-performance-programming)，建议修改。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@performance/sparse-array-check": "suggestion",
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
let index = 3;
let result: number[] = [];
result[index] = 0;
```

#### 反例

```
let count = 100000;
let arr1: number[] = new Array(count);
let arr2 = new Array<number>();
arr2[9999] = 0;
```

#### 规则集

```
plugin:@performance/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
