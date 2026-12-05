---
title: "Overview"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/component-overview-0000002434005924
fileName: component-overview-0000002434005924
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Component"
updated: "2026-10-26 08:59:36"
---
# Overview

#### Class/Struct Summary

| Class/Struct | Description |
| --- | --- |
| [IComponents](https://developer.huawei.com/consumer/cn/doc/doccenter-games/component-icomponents-0000002467604549) | 一组组件类型的结构体。 |
| [Name](https://developer.huawei.com/consumer/cn/doc/doccenter-games/component-name-0000002467524605) | 预设名字组件。 |
| [PgdPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-games/component-pgdposition-0000002433846100) | 预设位置组件。 |
| [PgdRotation](https://developer.huawei.com/consumer/cn/doc/doccenter-games/component-pgdrotation-0000002467604441) | 预设旋转组件。 |
| [PgdScale](https://developer.huawei.com/consumer/cn/doc/doccenter-games/component-pgdscale-0000002434005928) | 预设缩放组件。 |
| [PgdTransform](https://developer.huawei.com/consumer/cn/doc/doccenter-games/component-pgdtransform-0000002467524609) | 预设变换组件。 |

#### Interface Summary

| Interface | Description |
| --- | --- |
| IComponent | 定义组件的接口。 |
| IShared | 定义共享组件的接口 |

Sample Code

```
// 定义组件
public struct TestComponent1 : IComponent
{
    public int value;
    public override string ToString() => value.ToString();
}

// 定义共享组件
public struct SharedComponent1 : IShared
{
    public int value;
}
```

#### Attribute Summary

| Attribute | Description |
| --- | --- |
| ComponentLookupAttribute | 为ILookup组件指定专用的RangeLookup。 示例如下：[ComponentLookup(typeof(T))] |
| ComponentKeyAttribute | 为组件类型自定义序列化key。 示例如下： [ComponentKey("name")] |
| GenericTypeRegistrationAttribute | 用于注册泛型组件/标签的具体类型实例及其序列化key。 示例如下： [GenericTypeRegistration("comp-int", typeof(int))] |

Sample Code

```
// 声明Lookup组件类型为RangeLookup
[ComponentLookup(typeof(RangeLookup<,>))]
internal struct LookupStringRange : ILookup<string> 
{
    internal        string      value;
    public          string      GetLookup()   => value;
    public override string      ToString()    => value;
}

// 给定义的Tag指定序列化名称
[TagName("test-tag")]
public struct TestTag : ITag { }

// 给定义的Component指定序列化名称
[ComponentKey("test-component1")]
public struct TestComponent1 : IComponent
{
    public int value;
    public override string ToString() => value.ToString();
}

// 指定泛型组件/标签的具体类型以及序列化名称
[GenericTypeRegistration("generic-comp-int", typeof(int))]
[GenericTypeRegistration("generic-comp-string", typeof(string))]
public struct TestGenericComponent<T> : IComponent
{
    public T t1;
}
```
