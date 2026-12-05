---
title: "@hw-stylistic/one-var-declaration-per-line"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-one-var-declaration-per-line
fileName: ide-hmos-one-var-declaration-per-line
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > ArkTS代码风格规则@hw-stylistic"
updated: "2026-11-28 01:36:17"
---
# @hw-stylistic/one-var-declaration-per-line

变量声明时，要求一次仅声明一个变量。该规则仅检查.ets文件类型。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/one-var-declaration-per-line": "error"
  }
}
```

#### 选项

该规则无需配置额外选项。

#### 正例

```
let a: string = 'hello';
let b: string = 'world';
a += 'my';
b += 'my';

const c: string = 'hello';
const d: string = 'world';

console.info(`a: ${a}, b: ${b}, c: ${c}, d: ${d}`);
```

#### 反例

```
export {a, b};

// Split 'let' declarations into multiple statements.
const a: string = 'hello', b: string = 'world';
```

#### 规则集

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
