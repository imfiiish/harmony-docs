---
title: "查询频道信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-getrtmchannelinfo-harmonyos-0000002304504614
fileName: games-gamemme-getrtmchannelinfo-harmonyos-0000002304504614
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > HarmonyOS 5.0及以上 > 频道消息"
updated: "2026-10-26 08:59:33"
---
# 查询频道信息

订阅频道的过程中，如需查看指定频道的详细信息，如订阅玩家数量、玩家信息（RTM连接状态、属性等），可通过查询频道信息获取。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。

#### 开发步骤

1. 调用GameMediaEngine.getRtmChannelInfo方法，获取频道信息，例如指定频道的用户列表。
  ```
  const req: GetRtmChannelInfoReq = {
    channelId: xxxxx,
    isReturnMembers: true
  };
  gameMediaEngine.getRtmChannelInfo(req).catch((error) => {
      // 处理错误信息
  });
  ```
2. 在EventHandler接口的onGetRtmChannelInfo回调方法中，可以获取频道信息的查询结果。
  ```
  onGetRtmChannelInfo(result: GetRtmChannelInfoResult) {
    console.log(`onGetRtmChannelInfo: channelId = ${result.channelId}`);
  }
  ```
