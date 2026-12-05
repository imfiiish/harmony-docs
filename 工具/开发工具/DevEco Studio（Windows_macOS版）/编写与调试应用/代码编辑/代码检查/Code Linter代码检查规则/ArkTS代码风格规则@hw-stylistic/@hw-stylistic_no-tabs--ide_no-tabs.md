---
title: "@hw-stylistic/no-tabs"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-tabs
fileName: ide_no-tabs
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > ArkTS代码风格规则@hw-stylistic"
updated: "2026-11-28 01:34:47"
---
# @hw-stylistic/no-tabs

禁止使用tab作为缩进，推荐使用空格。该规则仅检查.ets文件类型。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/no-tabs": "error"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
export const message: string = 'Hello World';
```

#### 反例

```
export	const	message:	string = 'Hello World';
```

#### 规则集

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
