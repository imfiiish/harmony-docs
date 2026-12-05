---
title: "获取指定房间信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-getroom-harmonyos-0000002359901688
fileName: games-gamemme-getroom-harmonyos-0000002359901688
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 实时语音 > HarmonyOS 5.0及以上 > 房间功能"
updated: "2026-10-26 08:59:33"
---
# 获取指定房间信息

进入语音房间后，您可通过获取指定房间信息，实现房间信息页面展示功能。如需实现定时刷新房间信息功能，可自行通过轮询调用接口实现。

获取指定房间信息时，范围语音房间不会返回房间内其他玩家的信息。

#### 前提条件

您已[加入房间](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-voice-joinroom-roomid-harmonyos-0000002393661673)。

#### 开发步骤

调用

GameMediaEngine.getRoom

方法获取指定房间信息。

```
Room room = gameMediaEngine.getRoom(roomId);
```
