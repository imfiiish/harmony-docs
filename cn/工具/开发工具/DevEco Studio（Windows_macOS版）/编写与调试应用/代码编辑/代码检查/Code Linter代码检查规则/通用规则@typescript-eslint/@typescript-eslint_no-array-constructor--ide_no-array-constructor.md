---
title: "@typescript-eslint/no-array-constructor"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-array-constructor
fileName: ide_no-array-constructor
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:49"
---
# @typescript-eslint/no-array-constructor

不允许使用“Array”构造函数。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-array-constructor": "error"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
const length = 500;
Array(length);

export const newArr: number[] = new Array(['1'].length);

export const arr = ['0', '1', '2'];

export const createArray = (array: string) => new Array(array.length);
```

#### 反例

```
Array();

Array('0', '1', '2');

new Array('0', '1', '2');
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
