---
title: "@typescript-eslint/member-delimiter-style"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-member-delimiter-style
fileName: ide-hmos-member-delimiter-style
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:36:17"
---
# @typescript-eslint/member-delimiter-style

要求接口和类型别名中的成员之间使用特定的分隔符。

支持定义的分隔符有三种：分号、逗号、无分隔符。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/member-delimiter-style": "error"
  }
}
```

#### 选项

详情请参考[@typescript-eslint/member-delimiter-style选项](https://typescript-eslint.nodejs.cn/rules/member-delimiter-style/#options)。

#### 正例

```
// 默认接口/类型别名定义为多行的场景下，每个成员应以分号 (;) 分隔。 最后一个成员必须有一个分隔符。
// 默认接口/类型别名定义为单行的场景下，每个成员应以分号 (;) 分隔。最后一个成员不能有分隔符。
// 接口/类型别名中的任何换行符都会使其成为多行。
export interface Foo1 {
  name: string;

  greet(): string;
}

export interface Foo2 { name: string }
```

#### 反例

```
// missing semicolon delimiter
export interface Foo {
  name: string
  greet(): string
}

// using incorrect delimiter
export interface Bar {
  name: string,
  greet(): string,
}

// missing last member delimiter
export interface Baz {
  name: string;
  greet(): string
}
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
