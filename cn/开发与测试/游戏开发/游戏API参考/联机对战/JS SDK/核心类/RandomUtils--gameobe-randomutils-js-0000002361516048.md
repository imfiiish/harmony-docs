---
title: "RandomUtils"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-randomutils-js-0000002361516048
fileName: gameobe-randomutils-js-0000002361516048
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 核心类"
updated: "2026-10-26 08:59:39"
---
# RandomUtils

| Class Info |
| --- |
| export declare class RandomUtils 伪随机数生成器。 |

#### Constructor Summary

| Constructor Name |
| --- |
| [constructor](#section931693334716)(seed: number) 创建RandomUtils类的新实例。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| number | [getNumber](#section173715455354)() 返回伪随机数。 |

#### Constructors

#### constructor

| Constructor |
| --- |
| constructor(seed: number) 创建RandomUtils类的新实例。 |

**Parameters**

| Name | Description |
| --- | --- |
| seed | 随机数种子，正整数类型。 |

#### Methods

#### getNumber

| Method |
| --- |
| getNumber(): number 返回伪随机数。 |

**Return**

| Type | Description |
| --- | --- |
| number | 伪随机数，0~1之间的浮点数。 |

Sample Code

```
let seed = xxx;
const random = new window.GOBE.RandomUtils(Math.floor(seed)).getNumber();
```
