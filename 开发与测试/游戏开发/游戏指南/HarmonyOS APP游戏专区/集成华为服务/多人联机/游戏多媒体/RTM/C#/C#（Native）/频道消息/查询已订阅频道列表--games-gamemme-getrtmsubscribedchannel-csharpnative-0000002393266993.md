---
title: "查询已订阅频道列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-getrtmsubscribedchannel-csharpnative-0000002393266993
fileName: games-gamemme-getrtmsubscribedchannel-csharpnative-0000002393266993
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > C# > C#（Native） > 频道消息"
updated: "2026-10-26 08:59:34"
---
# 查询已订阅频道列表

当订阅若干频道后，可通过查询已订阅的频道列表信息，查看频道的订阅情况。

#### 前提条件

- 您已集成游戏多媒体基础SDK和实时信令模块。
- 您已创建游戏多媒体实例。

#### 开发步骤

调用[GameMediaEngine.GetRtmSubscribedChannelInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-gamemediaengine-csharp-native-0000002392723521#section754951911386)方法，即可查询当前已订阅的所有频道列表。

```
engine.GetRtmSubscribedChannelInfo(new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    string rtmSubscribedChannelInfoResult = data.Get<string>("data");
    // 处理业务逻辑
}));
```
