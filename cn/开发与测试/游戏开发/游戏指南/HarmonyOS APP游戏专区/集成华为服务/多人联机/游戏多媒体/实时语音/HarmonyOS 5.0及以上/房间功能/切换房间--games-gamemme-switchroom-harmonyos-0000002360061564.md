---
title: "切换房间"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-switchroom-harmonyos-0000002360061564
fileName: games-gamemme-switchroom-harmonyos-0000002360061564
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 实时语音 > HarmonyOS 5.0及以上 > 房间功能"
updated: "2026-10-26 08:59:32"
---
# 切换房间

玩家处于多房间状态下时，可通过切换语音房间实现进入不同房间发言。

在房间A中，一个玩家无论是否具备发送语音的能力，当该玩家由房间A切换至其他房间后，其在房间A中则仅具备接收语音的能力。当玩家由其他房间切换回房间A后，则其恢复在原房间A中的语音能力。

#### 前提条件

您至少已[加入](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voice-joinroom-roomid-harmonyos-0000002393661673)两个房间。

#### 开发步骤

1. 调用GameMediaEngine.switchRoom方法切换到指定房间。
  ```
  gameMediaEngine.switchRoom(roomId); // roomId:房间ID
  ```
2. 当玩家切换房间时，可在EventHandler接口的onSwitchRoom方法中实现相关回调处理。
  ```
  onSwitchRoom(roomId: string, code: number, msg: string) {
    console.log('onSwitchRoom : code=' + code + ', msg=' + msg + ', roomId = ' + roomId);
  }
  ```
