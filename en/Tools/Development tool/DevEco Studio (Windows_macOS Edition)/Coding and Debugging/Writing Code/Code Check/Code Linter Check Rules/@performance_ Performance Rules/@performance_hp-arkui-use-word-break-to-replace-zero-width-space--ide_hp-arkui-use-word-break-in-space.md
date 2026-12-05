---
title: "@performance/hp-arkui-use-word-break-to-replace-zero-width-space"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_hp-arkui-use-word-break-in-space
fileName: ide_hp-arkui-use-word-break-in-space
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/hp-arkui-use-word-break-to-replace-zero-width-space

Use **word-break** to replace zero-width spaces (\u200b).

You are advised to modify the code to comply with the ArkUI programming specifications.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkui-use-word-break-to-replace-zero-width-space": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
@Component
export struct MyComponent {
  private diskName: string = '';

  build() {
    Text(this.diskName)
      .textAlign(TextAlign.Start)
      .wordBreak(WordBreak.BREAK_ALL)
  }
}
```

#### Example of Incorrect Code

```
@Component
export struct MyComponent {
  private diskName: string = '';

  build() {
    Text(this.diskName.split("").join("\u200B"))
      .textAlign(TextAlign.Start)
  }
}
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
