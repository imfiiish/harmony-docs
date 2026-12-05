---
title: "查询频道信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-getrtmchannelinfo-csharp-minigame-0000002393227169
fileName: games-gamemme-getrtmchannelinfo-csharp-minigame-0000002393227169
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > C# > C#（小游戏） > 频道消息"
updated: "2026-10-26 08:59:34"
---
# 查询频道信息

订阅频道的过程中，如需查看指定频道的详细信息，如订阅玩家数量、玩家信息（RTM连接状态、属性等），可通过查询频道信息获取。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。

#### 开发步骤

1. 调用GameMediaEngineForMiniGames.GetRtmChannelInfo方法，查询频道信息，例如指定频道的用户列表。
  ```
  GetRtmChannelInfoReq req = new GetRtmChannelInfoReq();
  req.ChannelId = "579457***95";
  req.IsReturnMembers = true;
  engine.GetRtmChannelInfo(req);
  ```
2. 当查询频道信息时，您可进行相关回调处理。由于游戏多媒体SDK已对回调函数OnGetRtmChannelInfo进行了封装，只需注册OnGetRtmChannelInfoEvent事件监听，并实现OnGetRtmChannelInfoCallback委托函数即可。
  ```
  // 对事件进行监听
  callBackHandler.OnGetRtmChannelInfoEvent+= OnGetRtmChannelInfoCallbackImpl;
  
  // 监听处理
  void OnGetRtmChannelInfoCallbackImpl(GetRtmChannelInfoResult result)
  {
     // 根据返回结果做相应业务逻辑处理
  }
  ```
