---
title: "@hw-stylistic/space-before-blocks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_space-before-blocks
fileName: ide_space-before-blocks
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @hw-stylistic: ArkTS Code Style Rules"
updated: "2026-12-03 06:51:58"
---
# @hw-stylistic/space-before-blocks

Enforce spacing before blocks. This rule only checks .ets files.

Exceptions:

- If the first parameter of a function or the first element of an array is an object,No space is required before the opening brace.
- No space is required before the opening brace in template code.
- No space is required before the opening brace at the beginning of a line.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/space-before-blocks": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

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

#### Example of Incorrect Code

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

#### Rule Set

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
