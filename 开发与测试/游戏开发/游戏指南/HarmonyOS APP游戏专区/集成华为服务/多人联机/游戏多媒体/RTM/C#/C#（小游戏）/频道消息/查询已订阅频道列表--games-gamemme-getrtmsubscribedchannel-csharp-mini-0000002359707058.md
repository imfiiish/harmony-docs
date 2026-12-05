---
title: "查询已订阅频道列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-getrtmsubscribedchannel-csharp-mini-0000002359707058
fileName: games-gamemme-getrtmsubscribedchannel-csharp-mini-0000002359707058
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > C# > C#（小游戏） > 频道消息"
updated: "2026-10-26 08:59:34"
---
# 查询已订阅频道列表

当订阅若干频道后，可通过查询已订阅的频道列表信息，查看频道的订阅情况。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。

#### 开发步骤

1. 调用GameMediaEngineForMiniGames.GetRtmSubscribedChannelInfo方法，即可查询当前已订阅的所有频道列表。
  ```
  engine.GetRtmSubscribedChannelInfo();
  ```
2. 当查询当前已订阅的所有频道列表时，您可以进行相关回调处理。由于游戏多媒体SDK已对回调函数OnGetRtmSubscribedChannelInfo进行了封装，只需注册OnGetRtmSubscribedChannelInfoEvent事件监听，并实现OnGetRtmSubscribedChannelInfoCallback委托函数即可。
  ```
  // 对事件进行监听
  callBackHandler.OnGetRtmSubscribedChannelInfoEvent += OnGetRtmSubscribedChannelInfoImpl;
  
  //监听处理
  void OnGetRtmSubscribedChannelInfoImpl(GetRtmSubscribedChannelInfoResult result)
  {
       // 根据返回结果做相应业务逻辑处理
  }
  ```
