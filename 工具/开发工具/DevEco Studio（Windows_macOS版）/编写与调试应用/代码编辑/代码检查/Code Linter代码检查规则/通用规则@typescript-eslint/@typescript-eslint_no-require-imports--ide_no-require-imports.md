---
title: "@typescript-eslint/no-require-imports"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-require-imports
fileName: ide_no-require-imports
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:49"
---
# @typescript-eslint/no-require-imports

禁止使用“require()”语法导入依赖。

该规则仅支持对.js/.ts文件进行检查。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-require-imports": "error"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
// lib1 lib2 lib3为.js/.ts文件
import * as lib1 from './lib1';
import { lib2 } from './lib2';
import * as lib3 from './lib3';
```

#### 反例

```
// lib3为.js/.ts文件
import lib3 = require('./lib3');
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
