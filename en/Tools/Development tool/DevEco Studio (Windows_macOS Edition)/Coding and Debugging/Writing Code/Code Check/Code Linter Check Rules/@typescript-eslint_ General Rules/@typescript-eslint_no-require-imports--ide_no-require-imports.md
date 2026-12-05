---
title: "@typescript-eslint/no-require-imports"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-require-imports
fileName: ide_no-require-imports
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @typescript-eslint: General Rules"
updated: "2026-12-03 06:51:59"
---
# @typescript-eslint/no-require-imports

Disallow invocation of **require()**.

This rule applies only to .js and .ts files.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-require-imports": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// lib1, lib2, and lib3 are .js or .ts files.
import * as lib1 from './lib1';
import { lib2 } from './lib2';
import * as lib3 from './lib3';
```

#### Example of Incorrect Code

```
// lib3 is a .js or .ts file.
import lib3 = require('./lib3');
```

#### Rule Set

```
plugin:@typescript-eslint/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
