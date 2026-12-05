---
title: "@typescript-eslint/type-annotation-spacing"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-type-annotation-spacing
fileName: ide-hmos-type-annotation-spacing
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:36:18"
---
# @typescript-eslint/type-annotation-spacing

类型注释前后需要一致的空格风格。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/type-annotation-spacing": "error"
  }
}
```

#### 选项

详情请参考[@typescript-eslint/type-annotation-spacing选项](https://typescript-eslint.nodejs.cn/rules/type-annotation-spacing/#options)。

#### 正例

```
// 默认冒号前无空格，冒号后有空格
export const foo1: string = 'bar';

export declare function foo2(): string;

export class Foo3 {
  public name: string = 'hello';
}
// 默认箭头前后都有空格
export declare type Foo4 = () => void;
```

#### 反例

```
// 默认冒号前无空格，冒号后有空格
export const foo1 :string = 'bar';

export declare function foo2() :string;

export class Foo3 {
  public name :string = 'hello';
}
// 默认箭头前后都有空格
export declare type Foo4 = ()=>void;
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
