---
title: "@typescript-eslint/prefer-regexp-exec"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_prefer-regexp-exec
fileName: ide_prefer-regexp-exec
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/prefer-regexp-exec

Enforce **RegExp#exec** over **String#match** if no global flag (/g) is provided.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/prefer-regexp-exec": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
/thing/.exec('something');

'some things are just things'.match(/thing/g);

const text = 'something';
const search = /thing/;
search.exec(text);
```

#### Example of Incorrect Code

```
'something'.match(/thing/);

'some things are just things'.match(/thing/);

const text = 'something';
const search = /thing/;
text.match(search);
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
