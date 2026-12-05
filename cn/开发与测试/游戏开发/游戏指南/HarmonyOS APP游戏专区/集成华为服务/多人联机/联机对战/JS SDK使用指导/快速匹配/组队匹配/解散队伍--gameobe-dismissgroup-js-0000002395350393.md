---
title: "解散队伍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-dismissgroup-js-0000002395350393
fileName: gameobe-dismissgroup-js-0000002395350393
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 快速匹配 > 组队匹配"
updated: "2026-10-26 08:59:33"
---
# 解散队伍

当游戏未开始时，队长可以解散当前所处的队伍。

#### 前提条件

- 您已初始化联机对战SDK。
- 玩家为队长身份。

#### 开发步骤

1. 调用Client.dismissGroup方法解散队伍。
  ```
  global.client.dismissGroup()
  .then(() => {
    // 解散队伍成功
  }).catch((e) => {
    // 解散队伍失败
  });
  ```
2. 当队长解散当前队伍时，队伍内其他玩家可通过调用Group.onDismiss方法监听该事件。
  ```
  global.group.onDismiss(() => {
    // 解散队伍成功
  });
  ```
3. 当队长成功解散队伍后，原队伍内其他玩家可调用Group.removeAllListeners移除所有事件的监听。
  ```
  // 移除所有事件监听
  global.group.removeAllListeners();
  ```
