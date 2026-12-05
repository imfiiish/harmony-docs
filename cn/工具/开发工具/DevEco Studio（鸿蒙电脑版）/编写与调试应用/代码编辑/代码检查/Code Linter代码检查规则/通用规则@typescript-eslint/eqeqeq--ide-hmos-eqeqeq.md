---
title: "eqeqeq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-eqeqeq
fileName: ide-hmos-eqeqeq
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:36:18"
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

该规则无需配置额外选项。详情请参考[eslint/eqeqeq选项](https://eslint.nodejs.cn/docs/latest/rules/eqeqeq#选项)。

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

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
