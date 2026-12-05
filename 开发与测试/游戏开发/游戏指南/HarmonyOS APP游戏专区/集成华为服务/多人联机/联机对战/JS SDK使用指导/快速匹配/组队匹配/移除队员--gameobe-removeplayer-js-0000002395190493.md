---
title: "移除队员"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-removeplayer-js-0000002395190493
fileName: gameobe-removeplayer-js-0000002395190493
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 快速匹配 > 组队匹配"
updated: "2026-10-26 08:59:33"
---
# 移除队员

在组队阶段，如果队长不希望某个玩家参与到游戏中，可以将指定玩家移除出小队。

#### 前提条件

- 您已初始化联机对战SDK。
- 玩家为队长身份，被移除玩家属于当前队伍。
- 队伍未处于匹配状态。

#### 开发步骤

1. 队长调用Group.removePlayer方法移除指定玩家。
  ```
  // 被移除玩家的playerId
  const playerId = '{playerId}';
  global.group.removePlayer(playerId).then(() => {
    // 移除玩家中...
  }).catch((e) => {
    // 移除玩家失败
  });
  ```
2. 当队长移除队伍内玩家后，所有玩家将通过Group.onLeave方法收到事件通知。
  ```
  global.group.onLeave((res) => {
    // 判断是否为当前玩家离开队伍
    if(global.group.playerId === res.playerId){
      // 玩家被移除，做相关游戏逻辑处理
    }else{
      // 其他玩家离开队伍
    }
  });
  ```
3. 当玩家被移除队伍时，可以调用Group.removeAllListeners移除所有事件的监听，并将group对象清理掉。
  ```
  // 移除所有事件监听
  global.group.removeAllListeners();
  // 清理group对象
  global.group = null;
  ```
