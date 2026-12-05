---
title: "CopyMethod"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/archetype-copymethod-0000002476685085
fileName: archetype-copymethod-0000002476685085
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Archetype"
updated: "2026-10-26 08:59:38"
---
# CopyMethod

| Class/Struct Info |
| --- |
| CopyMethod(in T value, ref T target, in CopyContext context) 复制委托模板，在非blittable组件中，需要实现该方法，以支持组件的深拷贝。 当前开发者可以不手动实现CopyMethod，框架已实现默认深拷贝。 |

Sample Code

```
public struct TestCopyMethodComponent : IComponent
{
    public string componentName { get; set; }
    public List<int> list;
    public List<TestObj> TestObjs { get; set; }
    public static void CopyMethod(in TestCopyMethodComponent source, ref TestCopyMethodComponent target, in CopyContext context)
    {
        if (source.list == null)
        {
            target.list = null;
            return;
        }

        target.list ??= new List<int>();
        target.list.Clear();
        target.list.AddRange(source.list);

        target.TestObjs ??= new List<TestObj>();
        target.TestObjs.Clear();
        target.TestObjs.AddRange(source.TestObjs);
    }
}
```
