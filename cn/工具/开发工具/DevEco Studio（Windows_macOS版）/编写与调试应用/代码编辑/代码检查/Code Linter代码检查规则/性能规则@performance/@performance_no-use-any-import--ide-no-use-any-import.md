---
title: "@performance/no-use-any-import"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-no-use-any-import
fileName: ide-no-use-any-import
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 性能规则@performance"
updated: "2026-11-28 01:34:49"
---
# @performance/no-use-any-import

使用import的方式引入对应的模块时，建议按需引用变量代替“import *”的方式，以减少.ets文件的执行耗时和文件中所有export变量的初始化过程。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@performance/no-use-any-import": "warn",
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
// Index.ets
import { hilog } from '@kit.PerformanceAnalysisKit';
import { One } from '../utils/Numbers'; // It is recommended to reference variables on demand
hilog.info(0x0000, 'testTag', '%{public}d', One); // Only the variable One is used here
// Numbers.ets
export const One: number = 1;
export const Two: number = 2;
```

#### 反例

```
// Index.ets
import { hilog } from '@kit.PerformanceAnalysisKit';
import * as nm from '../utils/Numbers'; // The import * method is not recommended
hilog.info(0x0000, 'testTag', '%{public}d', nm.One); // Only the variable One is used here
// Numbers.ets
export const One: number = 1;
export const Two: number = 2;
```

#### 规则集

```
plugin:@performance/recommended
plugin:@performance/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
