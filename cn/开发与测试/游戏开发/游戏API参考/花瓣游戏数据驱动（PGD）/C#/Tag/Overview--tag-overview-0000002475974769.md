---
title: "Overview"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/tag-overview-0000002475974769
fileName: tag-overview-0000002475974769
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Tag"
updated: "2026-10-26 08:59:36"
---
# Overview

#### Class/Struct Summary

| Class/Struct | Description |
| --- | --- |
| [Inactive](https://developer.huawei.com/consumer/cn/doc/doccenter-games/tag-inactive-0000002475934237) | 预设的禁用标签类型。 |
| [ITags](https://developer.huawei.com/consumer/cn/doc/doccenter-games/tag-itags-0000002475974413) | 表示一组标签类型。 |

#### Interface Summary

| Interface | Description |
| --- | --- |
| ITag | 定义标签的接口。 |

Sample Code

```
// 定义标签
public struct TestTag : ITag { }
```

#### Attribute Summary

| Attribute | Description |
| --- | --- |
| TagNameAttribute | 为标签类型指定自定义序列化名称。 示例如下：[TagName("test-tag")] |
