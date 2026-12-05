---
title: "切换房间"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-switchroom-csharp-0000002359706962
fileName: games-gamemme-switchroom-csharp-0000002359706962
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 实时语音 > C#（Native） > 房间功能"
updated: "2026-10-26 08:59:32"
---
# 切换房间

玩家处于多房间状态下时，可通过切换语音房间实现进入不同房间发言。

切换房间后，玩家在其他已加入的语音房间中，仅具备接收语音的能力。如该玩家切换回原房间，则恢复原房间中的能力。

#### 前提条件

玩家至少已[加入](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voice-joinroom-roomid-csharp-0000002393227073)两个房间。

#### 开发步骤

1. 调用GameMediaEngine.SwitchRoom方法切换到指定房间。
  ```
  engine.SwitchRoom(roomId); // roomId不能为空
  ```
2. 当玩家切换房间时，您可进行相关回调处理。由于游戏多媒体SDK已对回调函数onSwitchRoom进行了封装，只需注册OnSwitchRoomCompleteEvent事件监听，并实现SwitchRoomCompleteCallback委托函数即可。
  ```
  // 对切换房间事件进行监听
  callBackHandler.OnSwitchRoomCompleteEvent += new SwitchRoomCompleteCallback(SwitchRoomImpl);
  
  // 监听处理
  void SwitchRoomImpl(string roomId, int code, string msg)
  {
     // 根据返回结果做相应业务逻辑处理
  }
  ```
