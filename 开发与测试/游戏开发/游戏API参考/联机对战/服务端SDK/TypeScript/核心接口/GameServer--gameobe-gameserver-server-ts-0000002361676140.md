---
title: "GameServer"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gameserver-server-ts-0000002361676140
fileName: gameobe-gameserver-server-ts-0000002361676140
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > 服务端SDK > TypeScript > 核心接口"
updated: "2026-10-26 08:59:40"
---
# GameServer

| Interface Info |
| --- |
| export interface GameServer 联机对战实时服务器回调。 |

#### Property Summary

| Name | Description |
| --- | --- |
| [onCreateRoom](#section323911317408) | 创建房间回调接口。 |
| [onStartFrameSync](#section09714469485) | 开始帧同步回调接口。 |
| [onStopFrameSync](#section118892578485) | 停止帧同步回调接口。 |
| [onConnect](#section7472371007) | 建立连接回调接口。 |
| [onDisconnect](#section1722145716019) | 断开连接回调接口。 |
| [onDestroyRoom](#section2159174074015) | 销毁房间回调接口。 |
| [onJoin](#section10228727154018) | 加入房间回调接口。 |
| [onLeave](#section149768351807) | 离开房间回调接口。 |
| [onRecvFrame](#section24024431611) | 接收帧消息回调接口。 |
| [onRecvFromClientV2](#section72025329413) | 接收客户端消息回调接口。 说明： 此接口为13.5.1版本新增，推荐使用。 |
| [onRecvFromClient](#section111603405404) | 接收客户端消息回调接口。 说明： 此接口后续将废弃，推荐您使用[onRecvFromClientV2](#section72025329413)接口。 |
| [onRequestFrameError](#section962610192416) | 请求补帧错误回调接口。 |
| [onInstantMessageFailed](#section33615413514) | 实时服务器发送实时消息失败回调接口。 |
| [onRoomPropertiesChange](#section1965812561132) | 房间信息更新回调接口。 |
| [onRoomPropertiesChangeFailed](#section1346172313510) | 房间信息更新失败回调接口。 |
| [onUpdateCustomProperties](#section8802134012319) | 玩家属性更新回调接口。 |
| [onUpdateCustomStatus](#section6466131216311) | 玩家状态更新回调接口。 |
| [onRealTimeServerConnected](#section6842185013211) | 实时服务器websocket连接建立回调接口。 |
| [onRealTimeServerDisconnected](#section19906614027) | 实时服务器websocket连接断开回调接口。 |

#### Properties

#### onCreateRoom

| Property |
| --- |
| onCreateRoom(args: ActionArgs) 创建房间回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onCreateRoom(args: GOBERTS.ActionArgs) {
    // 业务逻辑实现
}
```

#### onStartFrameSync

| Property |
| --- |
| onStartFrameSync(args: ActionArgs) 开始帧同步回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onStartFrameSync(args: GOBERTS.ActionArgs) {
    // 业务逻辑实现
}
```

#### onStopFrameSync

| Property |
| --- |
| onStopFrameSync(args: ActionArgs) 停止帧同步回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onStopFrameSync(args: GOBERTS.ActionArgs) {
    // 业务逻辑实现
}
```

#### onConnect

| Property |
| --- |
| onConnect(args: ActionArgs) 建立连接回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onConnect(args:GOBERTS.ActionArgs) {
    // 业务逻辑实现
}
```

#### onDisconnect

| Property |
| --- |
| onDisconnect(args: ActionArgs) 断开连接回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onDisconnect(args:GOBERTS.ActionArgs) {
    // 业务逻辑实现
}
```

#### onDestroyRoom

| Property |
| --- |
| onDestroyRoom(args: ActionArgs) 销毁房间回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onDestroyRoom(args: GOBERTS.ActionArgs) {
    // 业务逻辑实现
}
```

#### onJoin

| Property |
| --- |
| onJoin(playerInfo: FramePlayerInfo, args: ActionArgs) 加入房间回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| playerInfo | [FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-server-ts-0000002361676164) | 回调参数：帧数据玩家信息。 |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onJoin(playerInfo: GOBERTS.FramePlayerInfo, args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```

#### onLeave

| Property |
| --- |
| onLeave(playerInfo: FramePlayerInfo, args: ActionArgs) 离开房间回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| playerInfo | [FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-server-ts-0000002361676164) | 回调参数：帧数据玩家信息。 |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onLeave(playerInfo: GOBERTS.FramePlayerInfo, args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```

#### onRecvFrame

| Property |
| --- |
| onRecvFrame(msg: RecvFrameMessage \| RecvFrameMessage[], args: ActionArgs) 接收帧消息回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| msg | [RecvFrameMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvframemessage-server-ts-0000002395196213) \| [RecvFrameMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvframemessage-server-ts-0000002395196213)[] | 回调参数：帧消息。 |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onRecvFrame(msg: GOBERTS.RecvFrameMessage | GOBERTS.RecvFrameMessage[], args: GOBERTS.ActionArgs):void {
    // 业务逻辑实现
}
```

#### onRecvFromClientV2

| Property |
| --- |
| onRecvFromClientV2(msg: RecvFromClientInfo, args: ActionArgs) 接收客户端消息回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| msg | [RecvFromClientInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvfromclientinfo-server-ts-0000002361516288) | 回调参数：房间消息广播。 |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onRecvFromClientV2(msg: GOBERTS.RecvFromClientInfo, args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```

#### onRecvFromClient

| Property |
| --- |
| onRecvFromClient(args: ActionArgs) 接收客户端消息回调接口。 说明： 此接口后续将废弃，推荐您使用[onRecvFromClientV2](#section72025329413)接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onRecvFromClient(args: GOBERTS.ActionArgs) {
    // 业务逻辑实现
}
```

#### onRequestFrameError

| Property |
| --- |
| onRequestFrameError(error: GOBEError, args: ActionArgs) 请求补帧错误回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](#ZH-CN_TOPIC_0000002361676140__p08411254123619) | 回调参数：[错误码和码值信息](#ZH-CN_TOPIC_0000002361676140__p313711714525)。 |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**错误码**

| 错误码 | 值 | 说明 |
| --- | --- | --- |
| SDK_AUTO_REQUEST_FRAME_FAILED | 10002 | 自动补帧失败，请尝试重置帧ID后重试，具体可参考[补帧解决方案](https://developer.huawei.com/consumer/cn/forum/topic/0203938839802960035?fid=0101271690375130218)。 |
| ROOM_NOT_START_FRAME_SYNC | 102003 | 房间未开始帧同步，请先开始帧同步。 |
| REQUEST_FRAME_NUMBER_OVERRUN | 102014 | 请求帧数量超限，请减小请求的帧数量。 |

**Sample Code**

```
gameServer.onRequestFrameError(error: GOBERTS.GOBEError, args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```

#### onInstantMessageFailed

| Property |
| --- |
| onInstantMessageFailed(error: GOBEError, args: ActionArgs) 实时服务器发送实时消息失败回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](#ZH-CN_TOPIC_0000002361676140__p5381841257) | 回调参数：[错误码和码值信息](#ZH-CN_TOPIC_0000002361676140__p1438741155)。 |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**错误码**

| 错误码 | 值 | 说明 |
| --- | --- | --- |
| PARSE_MSG_FAILED | 102009 | 解析消息失败。 |
| INVALID_MESSAGE | 102016 | 不合法的即时消息。 |
| NO_VALID_TARGET_PLAYER | 102017 | 没有已连接的目的玩家（玩家均已掉线）。 |
| INVALID_MESSAGE_LENGTH | 102018 | 消息长度不合法，请校验消息长度。 |

**Sample Code**

```
gameServer.onInstantMessageFailed(error: GOBERTS.GOBEError, args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```

#### onRoomPropertiesChange

| Property |
| --- |
| onRoomPropertiesChange(msg: UpdateRoomInfo, args: ActionArgs) 房间信息更新回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| msg | [UpdateRoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updateroominfo-server-ts-0000002395196209) | 回调参数：可更新的房间信息。 |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onRoomPropertiesChange(msg: GOBERTS.UpdateRoomInfo, args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```

#### onRoomPropertiesChangeFailed

| Property |
| --- |
| onRoomPropertiesChangeFailed(error: GOBEError, args: ActionArgs) 房间信息更新失败回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](#ZH-CN_TOPIC_0000002361676140__p5381841257) | 回调参数：[错误码](#ZH-CN_TOPIC_0000002361676140__p374619215384)。 |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**错误码**

| 错误码 | 值 | 说明 |
| --- | --- | --- |
| COMMON_REQUEST_PARAM_ERR | 1001 | 请求参数错误，请检查接口请求参数。 |
| ROOM_INFO_NOT_EXIST | 101103 | 房间信息不存在，建议重新初始化。 |
| ROOM_OWNER_AND_PLAYER_MISMATCH | 101109 | 当前玩家不是房主，无权限更新房间信息。 |
| TARGET_OWNER_NOT_IN_ROOM | 101132 | 被转移的新房主不在当前房间。 |

**Sample Code**

```
gameServer.onRoomPropertiesChangeFailed(error: GOBERTS.GOBEError, args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```

#### onUpdateCustomProperties

| Property |
| --- |
| onUpdateCustomProperties(player: FramePlayerPropInfo, args: ActionArgs) 玩家属性更新回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| player | [FramePlayerPropInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerpropinfo-server-ts-0000002395196217) | 回调参数：帧数据玩家属性信息。 |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onUpdateCustomProperties(player: GOBERTS.FramePlayerPropInfo, args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```

#### onUpdateCustomStatus

| Property |
| --- |
| onUpdateCustomStatus(msg: PlayerStatusInfo, args: ActionArgs) 玩家状态更新回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| msg | [PlayerStatusInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerstatusinfo-server-ts-0000002361516292) | 回调参数：帧数据玩家状态信息。 |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onUpdateCustomStatus(msg: GOBERTS.PlayerStatusInfo, args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```

#### onRealTimeServerConnected

| Property |
| --- |
| onRealTimeServerConnected(args: ActionArgs) 实时服务器websocket连接建立回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onRealTimeServerConnected(args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```

#### onRealTimeServerDisconnected

| Property |
| --- |
| onRealTimeServerDisconnected(args: ActionArgs) 实时服务器websocket连接断开回调接口。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| args | [ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148) | 回调参数，具体请参见[ActionArgs](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148)。 |

**Sample Code**

```
gameServer.onRealTimeServerDisconnected(args: GOBERTS.ActionArgs): void {
    // 业务逻辑实现
}
```
