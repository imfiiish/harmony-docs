---
title: "移除房间内玩家"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-removeplayer-js-0000002361510596
fileName: gameobe-removeplayer-js-0000002361510596
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 管理房间"
updated: "2026-10-26 08:59:32"
---
# 移除房间内玩家

在房间中，如果房主不希望某个玩家参与到联机游戏中，可以将指定玩家移除出房间。

#### 前提条件

玩家为房主身份。

#### 开发步骤

1. 调用Room.removePlayer方法，根据playerId移除房间内指定玩家。
  ```
  global.room.removePlayer(playerId).then(() => {
    // 移除玩家成功，更新room
    global.room.update().then(() => {
      // 更新room成功后，做相关的游戏处理逻辑
    })
  }).catch((e) => {
    // 移除玩家失败
  });
  ```
2. 当房主移除房间内玩家后，所有玩家将通过Room.onLeave方法收到事件通知。
  ```
  global.room.onLeave(() => {
    if(playerInfo.playerId === global.room.playerId){
      // 当前玩家被移出房间，做游戏相关逻辑
    } else {
      // 其他玩家离开房间
    }
  });
  ```
3. 当玩家被移除出房间时，可调用Room.removeAllListeners移除所有事件的监听，并将room对象清理掉。
  ```
  // 移除所有事件监听
  global.room.removeAllListeners();
  // 清理room对象
  global.room = null;
  ```
