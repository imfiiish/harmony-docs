---
title: "@typescript-eslint/no-unused-expressions"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-unused-expressions
fileName: ide_no-unused-expressions
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:49"
---
# @typescript-eslint/no-unused-expressions

代码中禁止包含未使用的表达式。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-unused-expressions": "error"
  }
}
```

#### 选项

详情请参考[@typescript-eslint/no-unused-expressions选项](https://eslint.nodejs.cn/docs/rules/no-unused-expressions#选项)。

#### 正例

```
export const v1 = Number.MAX_VALUE;

if ('hello'.length === v1) {
  console.info('hello');
}

{
  const v2 = '0';
  console.info(v2);
}
```

#### 反例

```
Number.MAX_VALUE;

if ('0') '0';

{'0';}
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
