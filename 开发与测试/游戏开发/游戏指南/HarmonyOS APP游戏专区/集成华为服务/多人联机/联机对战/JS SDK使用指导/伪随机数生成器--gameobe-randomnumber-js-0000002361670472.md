---
title: "伪随机数生成器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-randomnumber-js-0000002361670472
fileName: gameobe-randomnumber-js-0000002361670472
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导"
updated: "2026-10-26 08:59:25"
---
# 伪随机数生成器

联机对战SDK内部实现了线性同余（linear congruential）伪随机数生成器。在对战游戏中，双方对战经常涉及到随机掉落物品、攻击暴击等，帧同步服务器需要能够确保对战双方的随机数相同，即掉落物品相同、暴击伤害相同等。因此，需要SDK提供一个随机数种子，客户端通过调用随机数生成器，可以确保在整个战斗过程中，每次触发随机数产生的结果相同。

#### 开发步骤

1. 初始化伪随机数生成器，并传入一个正整数作为参数，这个参数称为随机数种子。
  ```
  const randomUtils = new GOBE.RandomUtils(1234); // 1234：随机数种子
  ```
2. 调用RandomUtils.getNumber方法返回一个0~1之间的浮点数。
  使用相同随机数种子进行初始化，生成的随机数序列相同。
  ```
  const num = randomUtils.getNumber();
  ```
