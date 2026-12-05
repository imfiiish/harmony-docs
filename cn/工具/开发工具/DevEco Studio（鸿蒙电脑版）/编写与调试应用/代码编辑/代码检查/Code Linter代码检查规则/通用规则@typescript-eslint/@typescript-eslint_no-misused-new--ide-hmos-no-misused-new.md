---
title: "@typescript-eslint/no-misused-new"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-no-misused-new
fileName: ide-hmos-no-misused-new
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:36:18"
---
# @typescript-eslint/no-misused-new

要求正确地定义“new”和“constructor”。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-misused-new": "error"
  }
}
```

#### 选项

该规则无需配置额外选项。

#### 正例

```
export declare class C {
  public name: string;

  public constructor();
}
```

#### 反例

```
export declare class C {
  // 应该定义为constructor(): C
  public new(): C;
}

export interface I {
  // 不应该定义constructor
  constructor(): void;
}
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-code-linter)。
