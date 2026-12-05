---
title: "设置麦克风状态"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-enablemic-harmonyos-0000002393621541
fileName: games-gamemme-enablemic-harmonyos-0000002393621541
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 实时语音 > HarmonyOS 5.0及以上 > 语音功能"
updated: "2026-10-26 08:59:32"
---
# 设置麦克风状态

进入语音房间后，玩家如果不希望自身语音被房间内的其他玩家接收，可通过关闭自身麦克风实现。同时，还可以通过开启麦克风的方式快速解除自身静默状态。

初始化实例后，麦克风状态默认是开启的。

#### 前提条件

您已[加入房间](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voice-joinroom-roomid-harmonyos-0000002393661673)。

#### 开发步骤

1. 调用GameMediaEngine.enableMic方法开启/关闭玩家自身麦克风，并通过返回值获得操作结果。
  ```
  let result = gameMediaEngine.enableMic(isEnabled);// isEnabled：true表示开启麦克风，false表示关闭麦克风
  ```
2. 开启/关闭玩家自身麦克风成功后，房间内其他玩家可在EventHandler接口的onRemoteMicroStateChanged方法中收到该事件的回调通知。
  ```
  onRemoteMicroStateChanged(roomId: string, openId: string, isMute: boolean) {
    console.log('onRemoteMicroStateChanged : roomId = ' + roomId + ', openId = ' + openId + ', isMute=' + isMute);
  }
  ```
