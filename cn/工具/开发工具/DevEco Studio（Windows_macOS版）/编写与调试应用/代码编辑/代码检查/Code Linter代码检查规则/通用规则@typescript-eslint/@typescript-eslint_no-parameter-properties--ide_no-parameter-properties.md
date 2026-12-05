---
title: "@typescript-eslint/no-parameter-properties"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-parameter-properties
fileName: ide_no-parameter-properties
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:49"
---
# @typescript-eslint/no-parameter-properties

禁止在类构造函数中使用参数属性。

该规则仅支持对.js/.ts文件进行检查。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-parameter-properties": "error"
  }
}
```

#### 选项

默认禁止在构造函数中使用任何参数属性，如果想要使用某些属性，可以配置额外选项。

allows：接受一个字符串数组，数组中的属性可以使用。字符串支持以下值：

- readonly
- private
- protected
- public
- private readonly
- protected readonly
- public readonly

示例：

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-parameter-properties": ["error", {"allows": ["readonly"]}]
  }
}
```

#### 正例

```
export class Foo {
  public name: string;

  public constructor(name: string) {
    this.name = name;
  }
}
```

#### 反例

```
export class Foo {
  // 默认配置下，参数不允许使用readonly
  public constructor(public readonly name: string) {}
}
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
