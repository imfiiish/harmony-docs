---
title: "离开房间"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-leaveroom-harmonyos-0000002393661677
fileName: games-gamemme-leaveroom-harmonyos-0000002393661677
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 实时语音 > HarmonyOS 5.0及以上 > 房间功能"
updated: "2026-10-26 08:59:33"
---
# 离开房间

进入房间后，不论是否已进入游戏中，房间内玩家均可离开房间。

房间中所有玩家全部离开后，房间将会自动销毁。

#### 前提条件

您已[加入房间](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voice-joinroom-roomid-harmonyos-0000002393661673)。

#### 开发步骤

1. 调用GameMediaEngine.leaveRoom方法离开房间。
  - 普通玩家离开房间时，参数ownerId传null、空字符串或不传即可。
  - 房主离开房间时，参数ownerId传null、空字符串或不传，则表示随机指定新房主。
  ```
  gameMediaEngine.leaveRoom(roomId, ownerId);
  ```
2. 当玩家离开房间时，可在EventHandler接口的onLeaveRoom方法中实现相关回调处理。
  ```
  onLeaveRoom(roomId: string, code: number, msg: string) {
    console.log('onLeaveRoom : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
  }
  ```
  当玩家成功离开房间时，房间内其他玩家可在EventHandler接口的[onPlayerOffline](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-eventhandler-harmonyos-0000002392723353#section3571539508)方法中收到该事件的回调通知，并可根据需求对数据进行处理。
  ```
  onPlayerOffline(roomId: string, openId: string) {
    console.log('onPlayerOffline : openId=' + openId + ', roomId=' + roomId);
  }
  ```
