---
title: "@hw-stylistic/space-before-blocks"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_space-before-blocks
fileName: ide_space-before-blocks
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > ArkTS代码风格规则@hw-stylistic"
updated: "2026-11-28 01:34:48"
---
# @hw-stylistic/space-before-blocks

强制在“{”之前加空格。该规则仅检查.ets文件类型。

例外：

- 函数的第一个参数或者数组中的第一个元素是对象，对象的“{”之前不用加空格。
- 模板代码中的“{”之前不用加空格。
- 行首的“{”之前不用加空格。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/space-before-blocks": "error"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
export function a() {
  // doSomething
}

@Entry
@Component
struct Index {
  build() {
    Row() {
      Column() {
        Text('Hello World')
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### 反例

```
// Missing space before opening brace.
export function a(){
  // doSomething
}

@Entry
@Component
// Missing space before opening brace.
struct Index{
  // Missing space before opening brace.
  build(){
    // Missing space before opening brace.
    Row(){
      // Missing space before opening brace.
      Column(){
        Text('Hello World')
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### 规则集

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
