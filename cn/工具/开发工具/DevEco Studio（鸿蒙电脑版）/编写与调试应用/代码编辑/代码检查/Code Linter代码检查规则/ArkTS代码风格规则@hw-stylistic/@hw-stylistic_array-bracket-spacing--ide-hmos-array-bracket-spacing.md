---
title: "@hw-stylistic/array-bracket-spacing"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-array-bracket-spacing
fileName: ide-hmos-array-bracket-spacing
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > ArkTS代码风格规则@hw-stylistic"
updated: "2026-11-28 01:36:17"
---
# @hw-stylistic/array-bracket-spacing

强制数组“[”之后和“]”之前加空格。该规则仅检查.ets文件类型。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/array-bracket-spacing": "error"
  }
}
```

#### 选项

该规则无需配置额外选项。

#### 正例

```
export const arr = ['a', 'b'];
```

#### 反例

```
// There should be no space after '['.
// There should be no space before ']'.
export const arr = [ 'a', 'b' ];
```

#### 规则集

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
