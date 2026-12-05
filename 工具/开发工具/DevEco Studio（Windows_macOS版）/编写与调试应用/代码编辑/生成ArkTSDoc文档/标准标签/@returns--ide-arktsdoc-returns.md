---
title: "@returns"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arktsdoc-returns
fileName: ide-arktsdoc-returns
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 生成ArkTSDoc文档 > 标准标签"
updated: "2026-11-28 01:34:19"
---
# @returns

@returns标签用于记录函数返回值。

#### 语法

@returns [description]

#### 示例

```
/**
 * Returns the sum of a and b
 * @param a
 * @param b
 * @returns Sum of a and b
 */
export function sum(a: number, b: number): number{
  return a + b;
}
```
