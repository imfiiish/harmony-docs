---
title: "获取指定房间信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-getroom-csharp-0000002393266925
fileName: games-gamemme-getroom-csharp-0000002393266925
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 实时语音 > C#（Native） > 房间功能"
updated: "2026-10-26 08:59:33"
---
# 获取指定房间信息

进入语音房间后，您可通过获取全部房间信息，实现房间信息页面展示功能。如需实现定时刷新房间信息功能，可自行通过轮询调用接口实现。

#### 前提条件

玩家已[加入](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voice-joinroom-roomid-csharp-0000002393227073)房间。

#### 开发步骤

调用

GameMediaEngine.GetRoom

方法可以获取指定房间的信息。

```
// 使用roomId获取指定房间的信息
engine.GetRoom(roomId, new OpenHarmonyJSCallback(args => {
    OpenHarmonyJSObject data = args[0];
    string roomInfo = data.Get<string>("data");
    // 处理业务逻辑
}));
```
