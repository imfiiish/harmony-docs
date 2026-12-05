---
title: "@typescript-eslint/no-type-alias"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-type-alias
fileName: ide_no-type-alias
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:49"
---
# @typescript-eslint/no-type-alias

禁止使用类型别名。

该规则仅支持对.js/.ts文件进行检查。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-type-alias": "error"
  }
}
```

#### 选项

详情请参考[@typescript-eslint/no-type-alias选项](https://typescript-eslint.nodejs.cn/rules/no-type-alias/#options)。

#### 正例

```
interface Person {
  readonly firstName: string;
  readonly lastName: string;
  readonly age: number;
}

export function addPerson(person: Person): Person {
  return person;
}
```

#### 反例

```
// 不允许使用类型别名，建议使用接口替代
type Person = {
  readonly firstName: string;
  readonly lastName: string;
  readonly age: number;
};

export function addPerson(person: Person): Person {
  return person;
}
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
