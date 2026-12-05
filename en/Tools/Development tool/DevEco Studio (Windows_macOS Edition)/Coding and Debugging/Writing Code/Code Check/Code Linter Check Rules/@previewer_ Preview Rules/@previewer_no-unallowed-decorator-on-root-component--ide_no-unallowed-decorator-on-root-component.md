---
title: "@previewer/no-unallowed-decorator-on-root-component"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-unallowed-decorator-on-root-component
fileName: ide_no-unallowed-decorator-on-root-component
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @previewer: Preview Rules"
updated: "2026-12-03 06:51:52"
---
# @previewer/no-unallowed-decorator-on-root-component

Disallow direct preview of child components that contain decorators such as @Consume, @Link, @ObjectLink, and @Prop. Create a parent component with complete, valid, and runtime-independent default values, and inspect the preview effect of the child components within this parent component.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@previewer/no-unallowed-decorator-on-root-component": "warn"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
@Entry
@Component
struct LinkSampleContainer {
  @State message: string = 'Hello World';
  build() {
    Row() {
      LinkSample({message: this.message})
    }
  }
}
@Component
struct LinkSample {
  @Link message: string;
  build() {
    Row() {
      Text(this.message)
    }
  }
}
```

#### Example of Incorrect Code

```
@Preview
@Component
struct LinkSample {
  @Link message: string;
  build() {
    Row() {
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
