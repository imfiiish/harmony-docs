---
title: "@typescript-eslint/semi"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_semi
fileName: ide_semi
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:50"
---
# @typescript-eslint/semi

要求或不允许使用分号。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/semi": "error"
  }
}
```

#### 选项

详情请参考[@typescript-eslint/semi选项](https://eslint.nodejs.cn/docs/rules/semi#选项)。

#### 正例

```
export const name = 'ESLint';

export class Foo {
  public bar = '1';
}
```

#### 反例

```
// 默认在语句末尾需要加分号
export const name = 'ESLint'

export class Foo {
  // 默认在语句末尾需要加分号
  public bar = '1'
}
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
