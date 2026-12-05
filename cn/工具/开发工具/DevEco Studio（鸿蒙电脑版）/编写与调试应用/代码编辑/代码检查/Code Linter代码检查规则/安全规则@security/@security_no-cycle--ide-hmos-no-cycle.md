---
title: "@security/no-cycle"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-no-cycle
fileName: ide-hmos-no-cycle
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 安全规则@security"
updated: "2026-11-28 01:36:17"
---
# @security/no-cycle

该规则禁止使用循环依赖。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@security/no-cycle": "error"
  }
}
```

#### 选项

该规则无需配置额外选项。

#### 正例

```
// foo.ets
import {} from './bar';

// bar.ets
import {} from './index';
```

#### 反例

```
// foo.ets
import {} from './bar';

// bar.ets
import {} from './foo';
```

反例中foo.ets文件依赖了bar.ets文件，bar.ets文件同时依赖了foo.ets文件，造成了循环依赖。

#### 规则集

```
plugin:@security/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
