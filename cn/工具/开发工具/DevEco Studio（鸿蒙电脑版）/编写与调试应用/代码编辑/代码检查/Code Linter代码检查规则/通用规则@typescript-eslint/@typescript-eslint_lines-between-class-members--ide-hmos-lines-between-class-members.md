---
title: "@typescript-eslint/lines-between-class-members"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-lines-between-class-members
fileName: ide-hmos-lines-between-class-members
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:36:17"
---
# @typescript-eslint/lines-between-class-members

禁止或者要求类成员之间有空行分隔。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/lines-between-class-members": "error"
  }
}
```

#### 选项

详情请参考[@typescript-eslint/lines-between-class-members选项](https://typescript-eslint.nodejs.cn/rules/lines-between-class-members/#options)。

#### 正例

```
// 默认要求类成员之间有空行分隔
export class Foo {
  public baz() {
    console.info('baz');
  }

  public qux() {
    console.info('qux');
  }
}
```

#### 反例

```
// 默认要求类成员之间有空行分隔
export class Foo {
  public baz() {
    console.info('baz');
  }
  public qux() {
    console.info('qux');
  }
}
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
