---
title: "@typescript-eslint/consistent-type-assertions"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-consistent-type-assertions
fileName: ide-hmos-consistent-type-assertions
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:36:17"
---
# @typescript-eslint/consistent-type-assertions

强制使用一致的类型断言。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/consistent-type-assertions": "error"
  }
}
```

#### 选项

详情请参考[@typescript-eslint/consistent-type-assertions选项](https://typescript-eslint.nodejs.cn/rules/consistent-type-assertions/#options)。

#### 正例

```
// 默认推荐使用 ... as foo， 始终优先选择 const x = { ... } as T; 而不是const x: T = { ... };
interface MyType {
  name: string;
}
export const x: MyType = {
  name: 'hello'
};
export const y = x as object;
```

#### 反例

```
// 默认推荐使用 ... as foo， 始终优先选择 const x = { ... } as T; 而不是const x: T = { ... };
interface MyType {
  name: string;
}
export const x: MyType = {
  name: 'hello'
};
export const y = <object>x;
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
