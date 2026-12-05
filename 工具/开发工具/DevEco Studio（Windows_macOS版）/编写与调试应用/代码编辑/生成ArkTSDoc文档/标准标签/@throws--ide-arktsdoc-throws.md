---
title: "@throws"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arktsdoc-throws
fileName: ide-arktsdoc-throws
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 生成ArkTSDoc文档 > 标准标签"
updated: "2026-11-28 01:34:21"
---
# @throws

@throws标签用于函数，记录函数可能引发的错误。可以在一个ArkTSDoc注释中多次使用@throws标记。

#### 语法

@throws description

#### 示例

使用带有描述的 @throws 标记：

```
/**
 * @throws Will throw an error if the argument is null.
 */
export function bar(x: number) {
  throw new Error();
}
```
