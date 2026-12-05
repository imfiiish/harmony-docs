---
title: "消息通信"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gamedata-real-time-server-0000002361510720
fileName: gameobe-gamedata-real-time-server-0000002361510720
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > 实时服务器开发指导 > 代码开发"
updated: "2026-10-26 08:59:29"
---
# 消息通信

您可以使用ActionArgs.SDK相关方法实现一些消息管理的业务逻辑，包括发送消息给客户端、请求补帧等使用场景。

#### 发送消息给客户端

例如，当监听到客户端发送消息到实时服务器时，服务端可通过

ActionArgs.SDK.sendData

方法将收到的消息发送给房间内所有玩家。

```
const gameData = '{gameData}';
args.SDK.sendData(gameData).then( ()=> {
    // 发送游戏数据成功
}).catch( err => {
    // 发送游戏数据失败
});
```

#### 请求补帧

当实时服务器发现客户端丢帧时，服务端可通过

ActionArgs.SDK.requestFrame

方法请求补帧。

```
let beginFrameId = {beginFrameId};
let requestFrameSize = {requestFrameSize};
args.SDK.requestFrame(beginFrameId, requestFrameSize).then(() => {
// 请求补帧相关逻辑
}).catch(err => {
});
```

#### 查询当前应用是否开启自动补帧

如需查询当前应用是否开启自动补帧，服务端可通过

ActionArgs.SDK.getAutoFrame

方法进行获取。

```
if (args.SDK.getAutoFrame()) {
// 自动补帧相关逻辑处理
} else {
// 非自动补帧相关逻辑处理
}
```

#### 获取当前应用的帧率

如需查询当前应用的帧率，服务端可通过

ActionArgs.SDK.getFrameRate

方法进行获取。

```
let frameRate = args.SDK.getFrameRate();
```
