---
title: "定义SharedComponent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-sharedcomponent-definition-0000002498341246
fileName: pgd-sharedcomponent-definition-0000002498341246
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > SharedComponent"
updated: "2026-10-26 08:59:11"
---
# 定义SharedComponent

通过实现IShared接口，定义SharedComponent

```
// 定义共享组件
public struct SharedComponent1 : IShared
{
    public int value;
}
```
