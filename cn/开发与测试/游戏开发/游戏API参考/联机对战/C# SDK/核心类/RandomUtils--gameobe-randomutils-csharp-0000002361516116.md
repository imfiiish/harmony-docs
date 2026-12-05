---
title: "RandomUtils"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-randomutils-csharp-0000002361516116
fileName: gameobe-randomutils-csharp-0000002361516116
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 核心类"
updated: "2026-10-26 08:59:39"
---
# RandomUtils

| Class Info |
| --- |
| public static class RandomUtils 伪随机数生成器。 说明： RandomUtil类的命名空间为Com.Huawei.Game.Gobes。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| static void | [InitSeed](#section25771143193520)(randomSeed) 初始化随机数种子。 |
| static double | [GetRandom](#section173715455354)() 返回伪随机数。 |

#### Methods

#### InitSeed

| Method |
| --- |
| public static void InitSeed(long randomSeed) 初始化随机数种子。 |

**Parameters**

| Name | Description |
| --- | --- |
| randomSeed | 随机数种子。 |

Sample Code

```
float seed = 1.0;
RandomUtils.InitSeed((long)seed);
```

#### GetRandom

| Method |
| --- |
| public static double GetRandom() 返回伪随机数。 |

**Return**

| Type | Description |
| --- | --- |
| double | 伪随机数，0~1之间的浮点数。 |

Sample Code

```
RandomUtils.GetRandom();
```
