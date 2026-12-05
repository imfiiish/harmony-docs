---
title: "@typescript-eslint/adjacent-overload-signatures"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_adjacent-overload-signatures
fileName: ide_adjacent-overload-signatures
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:28"
---
# @typescript-eslint/adjacent-overload-signatures

建议函数重载的签名保持连续。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/adjacent-overload-signatures": "error",
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
export declare function bar(): void;
export declare function foo(a: string): void;
export declare function foo(a: number, b: number): void;
export declare function foo(a: number, b: string, c?: string): void;
```

#### 反例

```
export declare function foo(a: string): void;
export declare function bar(): void;
export declare function foo(a: number, b: number): void;
export declare function foo(a: number, b: string, c?: string): void;
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
