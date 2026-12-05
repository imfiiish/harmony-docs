---
title: "离开队伍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-leavegroup-js-0000002361670452
fileName: gameobe-leavegroup-js-0000002361670452
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 快速匹配 > 组队匹配"
updated: "2026-10-26 08:59:33"
---
# 离开队伍

当游戏未开始时，进入队伍的玩家均可选择离开当前队伍。

#### 前提条件

- 您已初始化联机对战SDK。
- 玩家已进入队伍，且未开始游戏。

#### 开发步骤

1. 调用Client.leaveGroup方法离开当前队伍。
  ```
  global.client.leaveGroup()
  .then(() => {
    // 离开队伍成功
  }).catch((e) => {
    // 离开队伍失败
  });
  ```
2. 当玩家离开队伍时，队伍内其他玩家可通过调用Group.onLeave方法监听该事件。
  ```
  global.group.onLeave((res) => {
    // 判断是否为当前玩家离开队伍
    if(global.group.playerId === res.playerId){
      // 被移除队伍，做相关游戏逻辑处理
    }else{
      // 其他玩家离开队伍
    }
  });
  ```
