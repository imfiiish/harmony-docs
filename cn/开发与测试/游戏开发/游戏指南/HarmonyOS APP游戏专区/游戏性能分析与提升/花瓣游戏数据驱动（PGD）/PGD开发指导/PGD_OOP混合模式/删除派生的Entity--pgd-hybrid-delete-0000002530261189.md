---
title: "删除派生的Entity"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-hybrid-delete-0000002530261189
fileName: pgd-hybrid-delete-0000002530261189
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > PGD/OOP混合模式"
updated: "2026-10-26 08:59:17"
---
# 删除派生的Entity

若需要在System中删除派生出的Entity，需使用CommandQueue，示例代码如下：

```
public class DestorySystem : PgdSystem<SampleComponent>
{
    protected overried void OnUpdate()
    {
        GetQuery().ForEachEntity((ref SampleComponent _, IEntity entity) => {
            CommandQueue.DestroyEntity(entity);
        })
        CommandQueue.Apply();
    }
}
```

PGD混合模式底层依赖对象池的回收机制，实现GameObject和实体的高效复用。对于使用混合模式的GameObject和实体，请勿在工程中显式调用GameObject销毁或Entity删除接口，避免运行出现错误。
