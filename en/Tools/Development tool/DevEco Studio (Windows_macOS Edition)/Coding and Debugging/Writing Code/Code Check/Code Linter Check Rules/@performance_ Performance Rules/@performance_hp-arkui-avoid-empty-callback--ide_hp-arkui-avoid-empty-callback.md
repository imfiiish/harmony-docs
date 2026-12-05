---
title: "@performance/hp-arkui-avoid-empty-callback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_hp-arkui-avoid-empty-callback
fileName: ide_hp-arkui-avoid-empty-callback
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:58"
---
# @performance/hp-arkui-avoid-empty-callback

Avoid empty system callbacks.

You are advised to modify the code to comply with the ArkUI programming specifications.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkui-avoid-empty-callback": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
@Component
struct MyComponent {
  doSomething() {
    // Service logic
  }

  build() {
    Button('Click', { type: ButtonType.Normal, stateEffect: true })
      .onClick(() => {
        this.doSomething()
      })
  }
}
```

#### Example of Incorrect Code

```
@Component
struct MyComponent {
  build() {
    Button('Click', { type: ButtonType.Normal, stateEffect: true })
      .onClick(() => {
         // No service logic
      })
  }
}
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
