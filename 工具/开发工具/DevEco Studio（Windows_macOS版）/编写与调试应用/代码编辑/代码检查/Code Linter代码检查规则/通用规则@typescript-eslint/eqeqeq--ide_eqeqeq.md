---
title: "eqeqeq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_eqeqeq
fileName: ide_eqeqeq
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:50"
---
# eqeqeq

要求使用===和!==。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "eqeqeq": "error"
  }
}
```

#### 选项

详情请参考[eslint/eqeqeq选项](https://eslint.nodejs.cn/docs/latest/rules/eqeqeq#选项)。

#### 正例

```
export function test(a: string, b: string) {
  return a === b;
}
```

#### 反例

```
export function test(a: string, b: string) {
  // Expected '===' and instead saw '=='.
  return a == b;
}
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
