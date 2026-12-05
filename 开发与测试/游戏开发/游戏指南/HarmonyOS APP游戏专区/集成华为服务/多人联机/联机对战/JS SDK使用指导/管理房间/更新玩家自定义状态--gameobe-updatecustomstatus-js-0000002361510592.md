---
title: "更新玩家自定义状态"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updatecustomstatus-js-0000002361510592
fileName: gameobe-updatecustomstatus-js-0000002361510592
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 管理房间"
updated: "2026-10-26 08:59:29"
---
# 更新玩家自定义状态

通过对玩家的自定义状态进行更新，可用于实现房间内玩家准备和取消准备等功能。

#### 前提条件

玩家已进入房间。

#### 开发步骤

1. 调用Player.updateCustomStatus方法更新玩家自定义状态。
  ```
  let ready = 1;
  global.player.updateCustomStatus(ready);
  ```
2. 当玩家更新自定义状态成功时，该玩家自己会通过Player.onCustomStatusChangeSuccess方法收到更新成功的事件通知。
  ```
  global.player.onCustomStatusChangeSuccess(() => {
    // 更新玩家自定义状态成功
  });
  ```
3. 当玩家更新自定义状态失败时，该玩家自己会通过Player.onCustomStatusChangeFailed方法收到更新失败的事件通知。
  ```
  global.player.onCustomStatusChangeFailed(error => {
    // 更新玩家自定义状态失败
  });
  ```
4. 当玩家更新自定义状态成功时，房间内所有玩家将通过Room.onUpdateCustomStatus方法收到事件通知。
  ```
  global.room.onUpdateCustomStatus(playerInfo =>{
    // 更新玩家自定义状态成功，更新room
    global.room.update().then(() => {
      // 更新room成功后，做相关的游戏处理逻辑
    })
  });
  ```
