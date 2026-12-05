---
title: "@typescript-eslint/keyword-spacing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_keyword-spacing
fileName: ide_keyword-spacing
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:58"
---
# @typescript-eslint/keyword-spacing

Enforce consistent spacing before and after keywords.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/keyword-spacing": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/keyword-spacing](https://eslint.org/docs/latest/rules/keyword-spacing#options).

#### Example of Correct Code

```
function isSatisfy1(): boolean {
  return true;
}

function isSatisfy2(): boolean {
  return false;
}
// By default, at least one space is required before and after keywords.
if (isSatisfy1()) {
  //...
} else if (isSatisfy2()) {
  //...
} else {
  //...
}
```

#### Example of Incorrect Code

```
function isSatisfy1(): boolean {
  return true;
}

function isSatisfy2(): boolean {
  return false;
}
// By default, at least one space is required before and after keywords.
if (isSatisfy1()) {
  //...
}else if(isSatisfy2()) {
  //...
}else{
  //...
}
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
