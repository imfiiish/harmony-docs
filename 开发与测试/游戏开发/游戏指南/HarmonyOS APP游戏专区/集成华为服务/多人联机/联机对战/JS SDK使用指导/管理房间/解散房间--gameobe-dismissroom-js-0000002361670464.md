---
title: "解散房间"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-dismissroom-js-0000002361670464
fileName: gameobe-dismissroom-js-0000002361670464
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 管理房间"
updated: "2026-10-26 08:59:32"
---
# 解散房间

创建房间后，如需销毁房间，可以将房间解散。

#### 前提条件

玩家为房主身份。

#### 开发步骤

1. 如需解散房间，调用Client.dismissRoom方法即可，当前仅支持房主解散房间。
  ```
  global.client.dismissRoom().then((client) => {
    // 解散房间成功
  }).catch((e) => {
    // 解散房间失败
  });
  ```
2. 当房主解散房间时，房间内的其他玩家将通过Room.onDismiss方法收到事件通知并自动退出房间。
  ```
  global.room.onDismiss(() => {
    // 房间解散成功，做游戏相关逻辑
  });
  ```
3. 当房间被房主解散时，原房间内其他玩家可调用Room.removeAllListeners()移除所有事件的监听。
  ```
  global.room.removeAllListeners();
  ```
