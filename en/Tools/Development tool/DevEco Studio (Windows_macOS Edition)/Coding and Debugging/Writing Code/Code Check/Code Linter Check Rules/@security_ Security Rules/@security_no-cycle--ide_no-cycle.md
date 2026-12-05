---
title: "@security/no-cycle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-cycle
fileName: ide_no-cycle
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @security: Security Rules"
updated: "2026-12-03 06:51:52"
---
# @security/no-cycle

Disallow cyclic dependencies.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@security/no-cycle": "error"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// foo.ets
import {} from './bar';

// bar.ets
import {} from './index';
```

#### Example of Incorrect Code

```
// foo.ets
import {} from './bar';

// bar.ets
import {} from './foo';
```

In the preceding example, the **foo.ets** file depends on the **bar.ets** file, and the **bar.ets** file also depends on the **foo.ets** file, resulting in a cyclic dependency.

#### Rule Set

```
plugin:@security/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
