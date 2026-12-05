---
title: "@typescript-eslint/triple-slash-reference"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_triple-slash-reference
fileName: ide_triple-slash-reference
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:52:00"
---
# @typescript-eslint/triple-slash-reference

Disallow certain triple slash directives in favor of ES6-style import declarations.

This rule reports errors on the use of the following triple slash directives:

```
/// <reference lib="..." />
/// <reference path="..." /> 
/// <reference types="..." />
```

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/triple-slash-reference": "error"
  }
}
```

#### Options

For details, see [@typescript-eslint/triple-slash-reference](https://typescript-eslint.io/rules/triple-slash-reference/#options).

#### Example of Correct Code

```
import { value } from 'code';
export { value };
```

#### Example of Incorrect Code

```
/// <reference path="code" />

globalThis.value;
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
