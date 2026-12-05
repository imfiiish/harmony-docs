---
title: "房间管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-real-time-server-0000002395190637
fileName: gameobe-room-real-time-server-0000002395190637
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > 实时服务器开发指导 > 代码开发"
updated: "2026-10-26 08:59:30"
---
# 房间管理

您可以使用ActionArgs.SDK相关方法实现一些房间管理的业务逻辑，包括获取房间信息、修改房间属性、移除房间内玩家以及解散房间等使用场景。

#### 获取房间信息

例如，当监听到客户端创建房间成功时，如需获取房间信息，可通过

ActionArgs.SDK.getRoomInfo

方法由实时服务器进行获取。

```
args.SDK.getRoomInfo().then( roomInfo => {
    // 获取房间信息成功
}).catch( err => {
    // 获取房间信息失败
});
```

#### 修改房间属性

例如，当创建房间成功后，如需修改房间属性，可通过[ActionArgs.SDK.updateRoomProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148#section1274165844511)方法由实时服务器进行修改。

```
let roomProperties = {
    customRoomProperties: "newRoomProperties",
    isPrivate: 0,
    roomName: "newRoomName",
    ownerId: "{ownerId}",
    isLock: 0,
}
args.SDK.updateRoomProperties(roomProperties).then(() => {
    args.SDK.log.info('updateRoomProperties success');
}).catch(err => {
    args.SDK.log.error('updateRoomProperties fail ' + err);
})
```

#### 移除房间内玩家

例如，当有玩家加入房间后，如需移除该玩家，可通过

ActionArgs.SDK.removePlayer

方法由实时服务器进行移除操作。

```
args.SDK.removePlayer('123456').then(() => {
    args.SDK.log.info('removePlayer success');
}).catch(err => {
    args.SDK.log.error('removePlayer fail ' + err);
})
```

#### 解散当前房间

例如，当所有玩家都退出房间后，如需解散房间，可通过

ActionArgs.SDK.dismiss

方法由实时服务器进行解散。

```
args.SDK.dismiss().then(() => {
    args.SDK.log.info('dismiss success');
}).catch(err => {
    args.SDK.log.error('dismiss fail ' + err);
})
```
