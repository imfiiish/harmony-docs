---
title: "定义Lookup组件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-lookup-definition-0000002483642393
fileName: pgd-lookup-definition-0000002483642393
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > Lookup"
updated: "2026-10-26 08:59:11"
---
# 定义Lookup组件

#### 基本Lookup组件

继承ILookup接口的Component。

```
using PGD;

// 字符串值索引组件
public struct PlayerName : ILookup<string>
{
    public string name;
    public string GetLookup() => name;
    public override string ToString() => name;
}

// 整数值索引组件
public struct PlayerLevel : ILookup<int>
{
    public int level;
    public int GetLookup() => level;
    public override string ToString() => level.ToString();
}

// 枚举值索引组件
public enum PlayerClass
{
    Warrior,
    Mage,
    Archer,
    Rogue
}

public struct PlayerClassComponent : ILookup<PlayerClass>
{
    public PlayerClass playerClass;
    public PlayerClass GetLookup() => playerClass;
    public override string ToString() => playerClass.ToString();
}
```

#### 实体引用组件

```
// 实体引用组件，用于建立实体间的关系
public struct Owner : ILinkComponent
{
    public IEntity entity;
    public string relationship;
    public IEntity GetLookup() => entity;
    public override string ToString() => $"Owner: {entity.Id}";
}

// 攻击目标组件
public struct AttackTarget : ILinkComponent
{
    public IEntity target;
    public float damage;
    public IEntity GetLookup() => target;
    public override string ToString() => $"Attacking: {target.Id}";
}
```
