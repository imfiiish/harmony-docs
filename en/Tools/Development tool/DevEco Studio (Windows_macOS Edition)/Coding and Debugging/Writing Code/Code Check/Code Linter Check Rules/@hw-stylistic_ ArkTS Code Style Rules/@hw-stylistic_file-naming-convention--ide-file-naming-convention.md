---
title: "@hw-stylistic/file-naming-convention"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-file-naming-convention
fileName: ide-file-naming-convention
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @hw-stylistic: ArkTS Code Style Rules"
updated: "2026-12-03 06:51:54"
---
# @hw-stylistic/file-naming-convention

Enforce file naming conventions for code files and resource files.

- For .js files, use the camelCase naming convention. For .ets/.ts files, use the PascalCase naming convention.
- For resource files, use either the camelCase or snake_case (using lowercase letters with underscores to separate words) naming convention.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/file-naming-convention": "error"
  }
}
```

#### Options

This rule checks the naming style of code files and resource files by default. You can also pass in **{selector: string}** as the parameter to specify whether to check only code files or resource files. **selector** can be set to **"resources"** or **"code"**.

Example:

1. The following configuration checks the naming style of only code files:

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/file-naming-convention": ["error", { "selector": "code" }]
  }
}
```

2. The following configuration checks the naming style of only resource files:

```
// code-linter.json5
{
  "rules": {
    "@hw-stylistic/file-naming-convention": ["error", { "selector": "resources" }]
  }
}
```

#### Example of Correct Code

```
// Code file names: Index.ets, EntryAbility.ets, index.js
// Resource file names: color.json, background.png, main_pages.json
```

#### Example of Incorrect Code

```
// Code file names: index.ets, ability.ets, Index.js
// Resource file names: String.json, BackGround.png
```

#### Rule Set

```
"plugin:@hw-stylistic/recommended"
"plugin:@hw-stylistic/all"
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
