---
title: "GameObject与Entity数据同步"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-hybrid-sync-0000002530261183
fileName: pgd-hybrid-sync-0000002530261183
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > PGD/OOP混合模式"
updated: "2026-10-26 08:59:19"
---
# GameObject与Entity数据同步

开发者可自定义数据同步System，使用GoLink实现GameObject和Entity之间的数据同步。如下以Transform属性为例：

```
public class HybridTransformSync : PgdSystem<GoLink, PgdLocalTransform>
{
    protected override void OnUpdate()
    {
        GetQuery().ForEachEntity((
            ref GoLink goLink, ref PgdLocalTransform transform, IEntity entity) =>
        {
            if (goLink.transform == null || goLink.gameObject == null)
            {
                Debug.LogError($"PgdHybridTransformSync: Invalid GoLink, gameObject or transform is null, entityId: {entity.Id}");
                return;
            }

            goLink.transform.position = transform.Position;
            goLink.transform.rotation = transform.Rotation;
        });
    }
}
```
