---
title: "加入房间"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-joinroom-js-0000002395350381
fileName: gameobe-joinroom-js-0000002395350381
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 加入指定房间"
updated: "2026-10-26 08:59:30"
---
# 加入房间

当房主创建好房间后，其他玩家通过获取并传入房间ID或房间短码，即可加入到该房间中。此种方式主要适用于棋牌、格斗等游戏的好友约战游戏玩法。

#### 前提条件

- 您已初始化联机对战SDK。
- 玩家已获取房间ID或房间短码。

#### 开发步骤

1. 调用Client.joinRoom方法并传入房间身份标识（房间ID或者房间短码），可加入到已创建的房间中。当加入房间失败时，该玩家可通过Client.onJoinRoomFailed方法收到失败事件通知。
  房主[创建房间](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-createjoinroom-js-0000002361670436)成功后，会生成一个房间ID和一个房间短码，其他玩家可凭借此房间ID或房间短码加入房间。
  ```
  // 房间ID或者房间短码
  const roomIdentity = '{roomIdentity}';
  // 当加入房间失败时，该玩家可通过如下方法收到失败事件通知
  global.client.onJoinRoomFailed((error) => {
    // 加入房间失败通知
  });
  global.client.joinRoom(roomIdentity,
    {customPlayerStatus: 0, customPlayerProperties: ''}).then((room) => {
       // 加入房间中
       global.room = room;
       global.player = room.player;
    }).catch((e) => {
       // 加入房间失败
    });
  ```
2. 当新玩家加入房间时，可通过Room.onJoin方法收到事件通知。
  ```
  global.room.onJoin((playerInfo) => {
    // 判断是否为当前玩家加入房间
    if(playerInfo.playerId === global.room.playerId) {
      // 加入房间成功，做相关游戏逻辑处理
    }
  });
  ```
