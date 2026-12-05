---
title: "@version"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arktsdoc-version
fileName: ide-arktsdoc-version
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 生成ArkTSDoc文档 > 标准标签"
updated: "2026-11-28 01:34:23"
---
# @version

@version标签用于记录项目的版本。

#### 语法

@version <version>

#### 示例

使用 @version 标签：

```
/**
 * Calculates the square root of a number.
 * @version 1.2.3
 */
export function sqrt(x: number): number {
  return Math.sqrt(x);
}
```
