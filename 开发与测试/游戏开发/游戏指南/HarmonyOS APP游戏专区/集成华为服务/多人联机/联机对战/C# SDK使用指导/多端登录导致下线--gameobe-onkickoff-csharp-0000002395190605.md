---
title: "多端登录导致下线"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-onkickoff-csharp-0000002395190605
fileName: gameobe-onkickoff-csharp-0000002395190605
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导"
updated: "2026-10-26 08:59:25"
---
# 多端登录导致下线

使用同一个玩家账号在不同终端设备上登录时，新登录的设备会将之前登录的旧设备已登录的账号踢下线，旧设备上登录的玩家将会收到离线通知。如需使用当前玩家账号继续在旧设备上游戏，则需要重新登录。

#### 前提条件

- 您已开通联机对战服务。
- 您已集成联机对战SDK。
- 您已成功登录游戏。

#### 开发步骤

当多端登录导致被踢下线时，旧设备上登录的玩家可通过[Client.OnKickOff](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-csharp-0000002361516112#section14221182915500)方法收到离线通知。

```
// 通过Global类的client属性获取client对象,绑定监听事件
Global.client.OnKickOff() => {
    // 玩家收到多端离线的通知，提示玩家已离线，需要重新登录
});
```
