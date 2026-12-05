---
title: "Prefab与模板Entity初始化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-hybrid-init-0000002498341252
fileName: pgd-hybrid-init-0000002498341252
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > PGD/OOP混合模式"
updated: "2026-10-26 08:59:11"
---
# Prefab与模板Entity初始化

```
public class SampleAuthoring : MonoBehaviour
{
    class Sample : PgdHybrid<SampleAuthoring>
    {
        // 在Handle方法中实现混合模式Entity初始化逻辑
        public override void Handle(SampleAuthoring authoring)
        {
            // 可自动基于该MonoBehaviour挂载的Prefab生成Entity
            var entity = GetHybridEntity();
            // 为Entity添加Component
            AddComponent<SampleComponent>(entity);
        }
    }
}
public struct SampleComponent : IComponent
{
}
```

将上述MonoBehaviour脚本挂载至Prefab资产，并将Prefab资产挂载至GameObject组件上，即可在初始化阶段自动生成包含Prefab属性的模板Entity。
