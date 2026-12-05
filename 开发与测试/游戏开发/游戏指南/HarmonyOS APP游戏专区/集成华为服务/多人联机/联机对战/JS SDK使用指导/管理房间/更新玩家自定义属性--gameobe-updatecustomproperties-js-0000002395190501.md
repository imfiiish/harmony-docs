---
title: "更新玩家自定义属性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updatecustomproperties-js-0000002395190501
fileName: gameobe-updatecustomproperties-js-0000002395190501
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 管理房间"
updated: "2026-10-26 08:59:30"
---
# 更新玩家自定义属性

通过更新玩家的自定义属性，可用于实现玩家自定义信息（如玩家昵称、等级等）的更新。

#### 前提条件

玩家已进入房间。

#### 开发步骤

1. 调用Player.updateCustomProperties方法更新玩家自定义属性。
  ```
  let props = "{'level':'10'}";
  global.player.updateCustomProperties(props);
  ```
2. 当玩家更新自定义属性成功时，该玩家自己会通过Player.onCustomPropertiesChangeSuccess方法收到更新成功的事件通知。
  ```
  global.player.onCustomPropertiesChangeSuccess(() => {
    // 更新玩家自定义属性成功
  });
  ```
3. 当玩家更新自定义属性失败时，该玩家自己会通过Player.onCustomPropertiesChangeFailed方法收到更新失败的事件通知。
  ```
  global.player.onCustomPropertiesChangeFailed(error => {
    // 更新玩家自定义属性失败
  });
  ```
4. 当玩家更新自定义属性成功时，房间内所有玩家将通过Room.onUpdateCustomProperties方法收到事件通知。
  ```
  global.room.onUpdateCustomProperties(playerInfo =>
  {
    // 更新属性玩家自定义属性成功
  });
  ```
