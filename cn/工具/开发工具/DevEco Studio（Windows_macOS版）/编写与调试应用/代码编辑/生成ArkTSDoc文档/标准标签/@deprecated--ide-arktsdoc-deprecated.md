---
title: "@deprecated"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arktsdoc-deprecated
fileName: ide-arktsdoc-deprecated
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 生成ArkTSDoc文档 > 标准标签"
updated: "2026-11-28 01:34:15"
---
# @deprecated

@deprecated标签指明一个标识在代码中已经被弃用。

#### 语法

@deprecated [<some text>]

#### 示例

可以单独使用@deprecated标记，也可以包含一些描述有关deprecated的详细信息的文本。

例：说明自版本2.0以来旧函数已被弃用

```
/**
 * @deprecated since version 2.0
 */
export function old() {}
```
