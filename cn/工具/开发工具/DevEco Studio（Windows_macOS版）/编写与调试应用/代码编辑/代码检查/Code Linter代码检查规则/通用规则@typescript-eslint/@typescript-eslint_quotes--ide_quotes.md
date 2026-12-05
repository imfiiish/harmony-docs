---
title: "@typescript-eslint/quotes"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_quotes
fileName: ide_quotes
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:50"
---
# @typescript-eslint/quotes

强制使用一致的反引号、双引号或单引号风格。

- 该规则默认检查字符串是否正确使用双引号。如需修改请参考选项。
- 该规则建议在对.ts文件进行检查时使用。如需检查.ets文件，建议使用@hw-stylistic/quotes。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/quotes": "error"
  }
}
```

#### 选项

详情请参考[@typescript-eslint/quotes选项](https://eslint.nodejs.cn/docs/latest/rules/quotes#选项)。

#### 正例

```
export const double = "double";
export const foo = `back
tick`;  // backticks are allowed due to newline
```

#### 反例

```
// 默认推荐使用双引号
export const single = 'single';
export const unescaped = 'a string containing "double" quotes';
export const backtick = `back\ntick`; // you can use \n in single or double quoted strings
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
