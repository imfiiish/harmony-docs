---
title: "@typescript-eslint/space-infix-ops"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-space-infix-ops
fileName: ide-hmos-space-infix-ops
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:36:18"
---
# @typescript-eslint/space-infix-ops

运算符前后要求有空格。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/space-infix-ops": "error"
  }
}
```

#### 选项

详情请参考[@typescript-eslint/space-infix-ops选项](https://eslint.nodejs.cn/docs/rules/space-infix-ops#选项)。

#### 正例

```
declare const a: number;
declare const b: number;
export const c = a + b;
```

#### 反例

```
declare const a: number;
declare const b: number;
export const c = a+b;
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
