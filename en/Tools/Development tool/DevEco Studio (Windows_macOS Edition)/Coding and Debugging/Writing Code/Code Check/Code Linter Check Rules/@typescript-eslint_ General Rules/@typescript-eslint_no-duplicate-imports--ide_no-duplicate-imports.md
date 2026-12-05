---
title: "@typescript-eslint/no-duplicate-imports"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-duplicate-imports
fileName: ide_no-duplicate-imports
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-duplicate-imports

Disallow duplicate module imports.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-duplicate-imports": "error"
  }
}
```

#### Options

For details, see [eslint/no-duplicate-imports](https://eslint.org/docs/latest/rules/no-duplicate-imports#options).

#### Example of Correct Code

```
// foo and bar indicate two files.
import { foo } from './foo';
import bar from './bar';
```

#### Example of Incorrect Code

```
// foo indicates a file.
import { foo } from './foo';
import { bar } from './foo';
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
