---
title: "Overview"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/lookup-overview-0000002443552702
fileName: lookup-overview-0000002443552702
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Lookup"
updated: "2026-10-26 08:59:36"
---
# Overview

#### Class/Struct Summary

| Class/Struct | Description |
| --- | --- |
| [ComponentLookup<TLookupComponent, TValue>](https://developer.huawei.com/consumer/cn/doc/doccenter-games/lookup-componentlookup-0000002476912557) | 索引ILookup<T>组件的结构体。 |
| [LinkComponentLookup<TLinkComponent>](https://developer.huawei.com/consumer/cn/doc/doccenter-games/lookup-linkcomponentlookup-0000002476832801) | 索引ILinkComponent组件的结构体。 |
| [LookupExtensions](https://developer.huawei.com/consumer/cn/doc/doccenter-games/lookup-lookupextensions-0000002443392810) | 提供查询所有或特定组件值的扩展方法的静态类。 |

#### Interface Summary

| Interface | Description |
| --- | --- |
| [ILookup<out T>](https://developer.huawei.com/consumer/cn/doc/doccenter-games/lookup-ilookup-0000002476938313) | 定义Lookup组件的接口。 |
| ILinkComponent | 定义链接组件的接口，继承了ILookup<IEntity>。 |

Sample Code

```
// 定义链接组件
public struct AttackComponent : ILinkComponent {
    public IEntity target;
    public int data;
    public IEntity GetLookup() => target;
    public override string ToString() => target.ToString();
}
// 定义Lookup组件
public struct LookupName : ILookup<string> {
    public string name;
    public string GetLookup() => name;
    public override string ToString() => name;
}
```
