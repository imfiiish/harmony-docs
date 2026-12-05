---
title: "QueryPattern"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/query-querypattern-0000002443578460
fileName: query-querypattern-0000002443578460
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Query"
updated: "2026-10-26 08:59:39"
---
# QueryPattern

| Class/Struct Info |
| --- |
| public static partial class QueryPattern 获取查询签名的静态类。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| QueryPattern<T1, ...> | [Get<T1, ...>](#section1031617010220)() 获取组件的签名。 |

#### Methods

#### Get<T1, ...>

| Method |
| --- |
| QueryPattern<T1, ...> Get<T1, ...>() 获取组件的签名。 T为IComponent，最多支持10个组件类型。 |

**Return**

| Type | Description |
| --- | --- |
| QueryPattern<T1, ...> | 组件签名。 |

**Sample Code**

```
// 创建QueryPattern
var pattern = QueryPattern.Get<PgdPosition>();
```
