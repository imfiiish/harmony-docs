---
title: "查询已订阅频道列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-getrtmsubscribedchannel-harmonyos-0000002338703697
fileName: games-gamemme-getrtmsubscribedchannel-harmonyos-0000002338703697
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > HarmonyOS 5.0及以上 > 频道消息"
updated: "2026-10-26 08:59:33"
---
# 查询已订阅频道列表

当订阅若干频道后，可通过查询已订阅的频道列表信息，查看频道的订阅情况。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。

#### 开发步骤

如需查询已订阅的频道列表，调用

GameMediaEngine.getRtmSubscribedChannelInfo

方法，即可获取当前已订阅的所有频道列表。

```
gameMediaEngine.getRtmSubscribedChannelInfo().then((result) => {
        // 可根据需求将数据进行处理
});
```
