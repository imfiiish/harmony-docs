---
title: "查询频道历史消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-getrtmchannelhistorymsg-harmonyos-0000002304664330
fileName: games-gamemme-getrtmchannelhistorymsg-harmonyos-0000002304664330
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > HarmonyOS 5.0及以上 > 频道消息"
updated: "2026-10-26 08:59:33"
---
# 查询频道历史消息

游戏多媒体实时信令功能支持查询频道历史消息，云侧只保存近7日内的频道历史消息，最多可获取100条历史消息记录。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。
- 您已订阅频道。

#### 开发步骤

1. 调用GameMediaEngine.getRtmChannelHistoryMessages方法，查询历史消息。
  ```
  const req: GetRtmChannelHistoryMessagesReq = {
    channelId: 579457***95,
    startTime: 1698996223000,
    count: 10
  };
  gameMediaEngine.getRtmChannelHistoryMessages(req).catch((error) => {
    // 处理错误信息
  });
  ```
2. 在EventHandler接口的onGetRtmChannelHistoryMessages回调方法中，可以获取频道历史消息的查询结果。
  ```
  onGetRtmChannelHistoryMessages(result: GetRtmChannelHistoryMessagesResult): void {
    console.log(`onGetRtmChannelHistoryMessages: channelId = ${result.channelId}`);
  }
  ```
