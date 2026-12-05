---
title: "屏蔽其他玩家"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-muteplayer-harmonyos-0000002360061572
fileName: games-gamemme-muteplayer-harmonyos-0000002360061572
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 实时语音 > HarmonyOS 5.0及以上 > 语音功能"
updated: "2026-10-26 08:59:33"
---
# 屏蔽其他玩家

在语音房间中，玩家如果不想接收房间内某个玩家的发言内容，可通过屏蔽其语音实现，但房间内其他玩家依然可以接收到被屏蔽语音玩家的发言。例如在同一房间内，玩家A屏蔽了玩家B的语音后，其他玩家依然可以正常接收玩家B的发言。

#### 前提条件

您已[加入房间](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voice-joinroom-roomid-harmonyos-0000002393661673)。

#### 屏蔽/打开指定玩家语音

1. 调用GameMediaEngine.mutePlayer方法屏蔽/打开房间内指定玩家语音。
  ```
  gameMediaEngine.mutePlayer(roomId, openId, isMuted); // roomId：房间ID; openId：玩家ID; isMuted：true表示屏蔽语音,false表示取消屏蔽
  ```
2. 当玩家屏蔽指定玩家语音时，可在EventHandler接口的onMutePlayer方法实现相关回调处理。
  ```
  onMutePlayer(roomId: string, openId: string, isMuted: boolean, code: number, msg: string) {
    console.log('onMutePlayer : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
  }
  ```

#### 屏蔽/打开其他全部玩家语音

- 屏蔽所有玩家后，不允许解除单个指定玩家的语音屏蔽。
- 如需屏蔽所有玩家语音，需确保已解除房间内其他所有玩家的语音屏蔽。

1. 调用GameMediaEngine.muteAllPlayers方法屏蔽/打开其他全部玩家语音。
  ```
  gameMediaEngine.muteAllPlayers(roomId, isMuted); // roomId：房间ID; isMuted：true表示屏蔽语音,false表示取消屏蔽
  ```
2. 当玩家屏蔽/打开其他全部玩家语音时，可在EventHandler接口的onMuteAllPlayers方法实现相关回调处理。
  ```
  onMuteAllPlayers(roomId: string, openIds: string[], isMuted: boolean, code: number, msg: string) {
    console.log('onMuteAllPlayers : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
  }
  ```
