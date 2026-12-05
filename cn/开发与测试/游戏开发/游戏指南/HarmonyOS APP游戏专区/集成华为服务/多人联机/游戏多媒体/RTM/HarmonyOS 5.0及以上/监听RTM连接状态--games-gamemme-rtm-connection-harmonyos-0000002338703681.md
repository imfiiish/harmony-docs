---
title: "监听RTM连接状态"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-rtm-connection-harmonyos-0000002338703681
fileName: games-gamemme-rtm-connection-harmonyos-0000002338703681
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > HarmonyOS 5.0及以上"
updated: "2026-10-26 08:59:25"
---
# 监听RTM连接状态

当玩家登录、登出或者网络连接发生变化时，RTM连接状态会发生改变。因此，为了保证消息收发顺畅，需实时监听RTM的连接状态变化，确保RTM处于连接状态。

#### 前提条件

- 您已集成游戏多媒体SDK。
- 您已创建游戏多媒体实例。

#### 开发步骤

在EventHandler接口的

onRtmConnectionChanged

方法中，可监听RTM连接状态的变化。

```
onRtmConnectionChanged(status: ConnectionStatus, reason: string) {
  console.log(`onRtmConnectionChanged: status = ${status}`);
}
```
