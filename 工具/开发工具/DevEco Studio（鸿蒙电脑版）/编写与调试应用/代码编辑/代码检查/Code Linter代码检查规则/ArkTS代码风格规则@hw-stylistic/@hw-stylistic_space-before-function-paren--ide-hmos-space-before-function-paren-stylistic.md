---
title: "@hw-stylistic/space-before-function-paren"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-space-before-function-paren-stylistic
fileName: ide-hmos-space-before-function-paren-stylistic
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > ArkTS代码风格规则@hw-stylistic"
updated: "2026-11-28 01:36:17"
---
# @hw-stylistic/space-before-function-paren

在函数名和“(”之间强制不加空格。该规则仅检查.ets文件类型。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/space-before-function-paren": "error"
  }
}
```

#### 选项

该规则无需配置额外选项。

#### 正例

```
function bar() {
  // doSomething
}
bar();
```

#### 反例

```
// Unexpected space before function parentheses.
function bar () {
  // doSomething
}
// Unexpected space before function parentheses.
bar  ();
```

#### 规则集

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
