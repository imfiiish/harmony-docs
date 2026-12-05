---
title: "基于模板Entity进行运行时Entity派生"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-hybrid-derivation-0000002530101217
fileName: pgd-hybrid-derivation-0000002530101217
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > PGD/OOP混合模式"
updated: "2026-10-26 08:59:14"
---
# 基于模板Entity进行运行时Entity派生

```
var singleEntityQuery = world.Query<SampleComponent>
if (singleEntityQuery.HasSingleton<SampleComponent>)
{
    var tempEntity = singleEntityQuery.GetSingleton<SampleComponent>();
    var entity = world.Instantiate(tempEntity);
}
```
