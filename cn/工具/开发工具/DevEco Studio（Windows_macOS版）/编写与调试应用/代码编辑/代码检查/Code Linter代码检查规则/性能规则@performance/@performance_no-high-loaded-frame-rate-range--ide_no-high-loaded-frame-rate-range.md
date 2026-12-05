---
title: "@performance/no-high-loaded-frame-rate-range"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-high-loaded-frame-rate-range
fileName: ide_no-high-loaded-frame-rate-range
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 性能规则@performance"
updated: "2026-11-28 01:34:49"
---
# @performance/no-high-loaded-frame-rate-range

不允许锁定最高帧率运行。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@performance/no-high-loaded-frame-rate-range": "warn",
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
import { displaySync } from '@kit.ArkGraphics2D';
let sync = displaySync.create();
sync.setExpectedFrameRateRange({
  expected: 60,
  min: 45,
  max: 60,
});
```

#### 反例

```
import { displaySync } from '@kit.ArkGraphics2D';
let sync = displaySync.create();
sync.setExpectedFrameRateRange({
  expected: 120,
  min: 120,
  max: 120,
});
```

#### 规则集

```
plugin:@performance/all
plugin:@performance/recommended
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
