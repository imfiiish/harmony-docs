---
title: "@previewer/no-page-method-on-preview-component"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-page-method-on-preview-component
fileName: ide_no-page-method-on-preview-component
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @previewer: Preview Rules"
updated: "2026-12-03 06:51:52"
---
# @previewer/no-page-method-on-preview-component

Disallow page methods such as **onPageShow**, **onPageHide**, and **onBackPress** on components other than @Entry decorated components.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@previewer/no-page-method-on-preview-component": "warn"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
@Entry
@Component
struct Index {
  @State message: string = 'Hello World';
  onPageShow(): void {}
  onPageHide(): void {}
  onBackPress(): void {}
  build() {
    Row() {
      Column() {
        Text(this.message)
      }
    }
  }
}
```

#### Example of Incorrect Code

```
@Preview
@Component
struct Index {
  @State message: string = 'Hello World';
  onPageShow(): void {}
  onPageHide(): void {}
  onBackPress(): void {}
  build() {
    Column() {
      Text(this.message)
    }
  }
}
```

#### Rule Set

```
plugin:@previewer/recommended
plugin:@previewer/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
