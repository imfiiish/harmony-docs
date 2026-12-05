---
title: "Room"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-js-0000002395195985
fileName: gameobe-room-js-0000002395195985
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 核心类"
updated: "2026-10-26 08:59:37"
---
# Room

| Class Info |
| --- |
| export declare class Room 联机对战房间管理类。 |

#### Constructor Summary

| Constructor Name |
| --- |
| [constructor](#section931693334716)(client: [Client](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-js-0000002361516044), config: [RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-js-0000002395355913)) 构造Room类的新实例。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| appId | string | 应用ID。 |
| roomId | string | 房间ID。 |
| groupId | string | 队伍ID。 |
| openId | string | 玩家ID。取值范围为1~128个字符。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |
| playerId | string | 玩家联机对战账号ID。 说明： 联机对战服务在初始化后，根据玩家ID为用户玩家生成的联机对战账号ID。 |
| lastRoomId | string | 上次断线的房间ID。 |
| roomType | string | 房间类型。 |
| roomName | string | 房间名称。 |
| roomCode | string | 房间短码。 |
| customRoomProperties | string | 自定义房间属性。 |
| ownerId | string | 房主ID。 |
| isPrivate | number | 房间是否私有。 0：公开1：私有 默认为公开状态。 |
| maxPlayers | number | 房间最大支持人数，取值范围为[1, 100]。 |
| players | [PlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerinfo-js-0000002361516084)[] | 房间玩家列表。 |
| router | [RouterInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-routerinfo-js-0000002361516076) | 路由信息。 |
| createTime | number | 创建时间。 |
| player | [Player](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-player-js-0000002395355889) | 玩家自己。 |
| isSyncing | boolean | 房间是否处于帧同步。 true：处于帧同步false：不处于帧同步 默认值为false。 |
| [onJoin](#section11321164309) | function | 加入房间监听。 |
| [onJoinFailed](#section25761439111613) | function | 加入房间失败监听。 说明： 此监听后续将废弃，推荐您使用[onJoinRoomFailed](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-js-0000002361516044#section37661716111417)监听方法。 |
| [onConnect](#section4981161272516) | function | websocket连接建立监听。 |
| [onLeave](#section2284318513) | function | 离开房间监听。 |
| [onStartFrameSync](#section78275211657) | function | 开始帧同步监听。 |
| [onStopFrameSync](#section95221436957) | function | 结束帧同步监听。 |
| [onRecvFrame](#section82186813610) | function | 接收帧消息监听。 |
| [onRequestFrameError](#section059433420611) | function | 请求补帧失败监听。 |
| [onDismiss](#section98426481967) | function | 房间解散监听。 |
| [onDisconnect](#section388281874) | function | websocket异常断开连接监听。 |
| [onUpdateCustomStatus](#section167951123931) | function | 玩家状态更新监听。 |
| [onUpdateCustomProperties](#section1749013421039) | function | 玩家属性更新监听。 |
| [onRoomPropertiesChange](#section591542849) | function | 房间信息更新监听。 |
| [onRoomPropertiesChangeFailed](#section3289196192220) | function | 房间信息更新失败监听。 |
| [onRecvFromClient](#section1733334202920) | function | 收到房间内其他玩家消息广播监听。 |
| [onSendToClientFailed](#section27793449292) | function | 房间内发送消息异常监听。 |
| [onRecvFromServer](#section13162043144510) | function | 接收实时服务器消息广播监听。 |
| [onSendToServerFailed](#section42171027101016) | function | 发送实时消息异常监听。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| void | [removeAllListeners](#section163041724173911)() 移除所有事件监听。 |
| Promise<void> | [dismiss](#section946412506543)() 解散房间。 |
| Promise<void> | [leave](#section1370156105614)() 离开房间。 |
| void | [reconnect](#section7567415154414)(palyerConfig) 房间内重连。 |
| void | [requestFrame](#section155902554211)(beginFrameId, size) 请求补帧。 |
| void | [sendFrame](#section142231447462)(frameData) 发送帧数据。 |
| Promise<void> | [startFrameSync](#section1231911283719)() 开始帧同步。 |
| Promise<void> | [stopFrameSync](#section373813363816)() 结束帧同步。 |
| Promise<Room> | [update](#section784813131994)() 玩家获取房间最新信息。 |
| void | [updateRoomProperties](#section850868112717)(updateRoomInfo) 房主更新房间信息。 |
| Promise<void> | [removePlayer](#section841062718417)(playerId): Promise<void> 移除房间内玩家。 |
| void | [resetRoomFrameId](#section17522125229)(frameId) 重置房间帧同步的起始帧ID。 |
| Promise<void> | [sendToClient](#section19419214453)(sendToClientInfo): Promise<void> 发送消息给房间内其他玩家。 |
| void | [sendToServer](#section860464713238)(msg) 发送消息给实时服务器。 |

#### Constructors

#### constructor

| Constructor |
| --- |
| constructor(client: [Client](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-js-0000002361516044), config: [RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-js-0000002395355913)) 构造Room类的新实例。 |

**Parameters**

| Name | Description |
| --- | --- |
| client | 联机对战客户端构造类。 |
| config | 房间信息。 |

#### Properties

#### onJoin

| Property |
| --- |
| onJoin(callBack: onJoinCallBack) 加入房间监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| player | [FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-0000002395196037) | 回调参数：帧数据玩家信息。 |

Sample Code

```
room.onJoin((player) => {
  // 有玩家加入房间，做相关游戏逻辑处理
});
```

#### onJoinFailed

| Property |
| --- |
| onJoinFailed(callBack: onJoinFailedCallBack) 加入房间失败监听。 说明： 此监听后续将废弃，推荐您使用[onJoinRoomFailed](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-js-0000002361516044#section37661716111417)监听方法。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gobeerror-js-0000002395195989) | 回调参数。 |

Sample Code

```
room.onJoinFailed((error) => {
  // 加入房间失败后，做相关游戏逻辑处理
});
```

#### onConnect

| Property |
| --- |
| onConnect(callBack: onConnectCallBack) websocket连接建立监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| player | [FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-0000002395196037) | 回调参数：帧数据玩家信息。 |

Sample Code

```
room.onConnect((player) => {
  // 有玩家的websocket建立了连接，表明该玩家可以接受/发送帧数据以及实时消息
});
```

#### onLeave

| Property |
| --- |
| onLeave(callBack: onLeaveCallBack) 离开房间监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| player | [FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-0000002395196037) | 回调参数：帧数据玩家信息。 |

Sample Code

```
room.onLeave((player) => {
  // 有玩家离开房间，做相关游戏逻辑处理
});
```

#### onStartFrameSync

| Property |
| --- |
| onStartFrameSync(callBack: onStartFrameSyncCallBack) 开始帧同步监听。 |

Sample Code

```
room.onStartFrameSync(() => {
  // 接收帧同步开始通知，做相关游戏逻辑处理
});
```

#### onStopFrameSync

| Property |
| --- |
| onStopFrameSync(callBack: onStartFrameStopCallBack) 结束帧同步监听。 |

Sample Code

```
room.onStopFrameSync(() => {
  // 接收帧同步停止通知，做相关游戏逻辑处理
});
```

#### onRecvFrame

| Property |
| --- |
| onRecvFrame(callBack: onRecvFrameCallBack) 接收帧消息监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| msg | [RecvFrameMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-serverframemessage-0000002395355933) \| [RecvFrameMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-serverframemessage-0000002395355933)[] | 回调参数：帧消息。 |

Sample Code

```
room.onRecvFrame((msg) => {
  // 处理帧数据msg
});
```

#### onRequestFrameError

| Property |
| --- |
| onRequestFrameError(callBack: onRequestFrameErrorCallBack) 请求补帧失败监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gobeerror-js-0000002395195989) | 回调参数：错误码和码值信息。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| SDK_AUTO_REQUEST_FRAME_FAILED | 10002 | 自动补帧失败，请尝试重置帧ID后重试，具体可参考[补帧解决方案](https://developer.huawei.com/consumer/cn/forum/topic/0203938839802960035?fid=0101271690375130218)。 |
| ROOM_NOT_START_FRAME_SYNC | 102003 | 房间未开始帧同步，请先开始帧同步。 |
| REQUEST_FRAME_NUMBER_OVERRUN | 102014 | 请求帧数量超限，请减小请求的帧数量。 |

Sample Code

```
room.onRequestFrameError((error) => {
  // 请求补帧失败，做相关游戏逻辑处理
  if(error.code === 10002){
    // 补帧失败，重置帧ID后重新补帧
    room.resetRoomFrameId(xx);
  }
});
```

#### onDismiss

| Method |
| --- |
| onDismiss(callBack: onDismissCallBack) 房间解散监听。 |

Sample Code

```
room.onDismiss(() => {
  // 房间解散，做相关游戏逻辑处理
});
```

#### onDisconnect

| Property |
| --- |
| onDisconnect(callBack: onDisconnectCallBack) 异常断开连接监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| player | [FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-0000002395196037) | 回调参数：帧数据玩家信息。 |
| event | CloseEvent | 选填，回调参数：websocket连接断开的回调事件。 |

Sample Code

```
room.onDisconnect((playerInfo) => {
  // 当前玩家断线
  if(playerInfo.playerId === room.playerId){
     // 重连逻辑
  }
});
```

#### onUpdateCustomStatus

| Property |
| --- |
| onUpdateCustomStatus(callBack: onUpdateCustomStatusCallBack) 玩家状态更新监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| player | [UpdateCustomStatusResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updatecustomstatusresponse-0000002395355925) | 回调参数：更新玩家状态响应信息。 |

Sample Code

```
room.onUpdateCustomStatus((playerInfo) => {
  // 玩家状态更新，做相关游戏逻辑处理
});
```

#### onUpdateCustomProperties

| Property |
| --- |
| onUpdateCustomProperties(callBack: onUpdateCustomPropertiesCallBack) 玩家属性更新监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| player | [UpdateCustomPropertiesResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updatecustompropertiesresponse-0000002361516088) | 回调参数：更新玩家属性响应信息。 |

Sample Code

```
room.onUpdateCustomProperties((player) => {
  // 玩家属性更新，做相关游戏逻辑处理
});
```

#### onRoomPropertiesChange

| Property |
| --- |
| onRoomPropertiesChange(callBack: onRoomPropertiesChangeCallBack) 房间信息更新监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| roomInfo | [RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-js-0000002395355913) | 回调参数：房间信息。 |

Sample Code

```
room.onRoomPropertiesChange((roomInfo) => {
  // 房间信息更新，做相关游戏逻辑处理
});
```

#### onRoomPropertiesChangeFailed

| Property |
| --- |
| onRoomPropertiesChangeFailed(callBack: onRoomPropertiesChangeFailedCallBack) 房间信息更新失败监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gobeerror-js-0000002395195989) | 回调参数：错误码和码值信息。 |

Sample Code

```
room.onRoomPropertiesChangeFailed((error) => {
  // 房间信息更新失败后，做相关游戏逻辑处理
});
```

#### onRecvFromClient

| Property |
| --- |
| onRecvFromClient(callBack: onRecvFromClientCallBack) 收到房间内其他玩家消息广播监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| recvFromClientInfo | [RecvFromClientInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvfromclientinfo-js-0000002395355917) | 回调参数：房间广播消息。 |

Sample Code

```
room.onRecvFromClient((recvFromClientInfo) => {
  // 接收到房间内的玩家消息，做相关游戏逻辑处理
});
```

#### onSendToClientFailed

| Property |
| --- |
| onSendToClientFailed(callBack: onSendToClientFailedCallBack) 房间内发送消息异常监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gobeerror-js-0000002395195989) | 回调参数：错误码和码值信息。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| INVALID_MESSAGE | 102016 | 不合法的即时消息，请检查Room.SendToClient接口的消息入参。 |
| NO_VALID_TARGET_PLAYER | 102017 | 没有已连接的目的玩家（玩家均已掉线）。 |
| INVALID_MESSAGE_LENGTH | 102018 | 消息长度不合法，请校验消息长度。 |

Sample Code

```
room.onSendToClientFailed((error) => {
  // 玩家发送消息异常，做相关游戏逻辑处理
});
```

#### onRecvFromServer

| Property |
| --- |
| onRecvFromServer(callBack: onRecvFromServerCallBack) 收到实时服务器消息广播监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| recvFromServerInfo | [RecvFromServerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvfromserverinfo-0000002395196045) | 回调参数：实时服务器广播消息。 |

Sample Code

```
room.onRecvFromServer((recvFromServerInfo) => {
  // 接收到实时服务器消息，做相关游戏逻辑处理
});
```

#### onSendToServerFailed

| Property |
| --- |
| onSendToServerFailed(callBack: onSendToServerFailedCallBack) 房间内发送消息异常监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gobeerror-js-0000002395195989) | 回调参数：错误码和码值信息。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| INVALID_MESSAGE_LENGTH | 102018 | 消息长度不合法，请校验Room.sendToServer接口中的消息长度。 |
| INVOKE_WISE_FUNCTION_FAILED | 105004 | 调用实时服务器失败，请检查实时服务器日志。 |

Sample Code

```
room.onSendToServerFailed((error) => {
  // 发送实时消息异常，做相关游戏逻辑处理
});
```

#### Methods

#### removeAllListeners

| Method |
| --- |
| removeAllListeners() 移除所有事件监听。 |

Sample Code

```
room.removeAllListeners();
```

#### dismiss

| Method |
| --- |
| dismiss(): Promise<void> 解散房间，仅房主可操作。 |

#### leave

| Method |
| --- |
| leave(): Promise<void> 离开房间。 |

#### reconnect

| Method |
| --- |
| reconnect(playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)) 房间内重新连接。 |

**Parameters**

| Name | Description |
| --- | --- |
| playerConfig | 选填，玩家信息配置。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| JOIN_OR_CREATE_ROOM_FAILED | 91001 | 网络异常，请稍后重试。 |
| SDK_NOT_IN_ROOM | 90002 | 玩家不在房间中。 |

Sample Code

```
room.reconnect().then(() => {
  // 重连成功
}).catch((error) => {
  // 重连失败
});
```

#### requestFrame

| Method |
| --- |
| requestFrame(beginFrameId: number, size: number): void 请求补帧。 注意： 当发生帧数据丢失时，如果使用SDK的自动补帧能力，玩家则无需再调用此接口手动请求补帧，否则会发生冲突。 |

**Parameters**

| Name | Description |
| --- | --- |
| beginFrameId | 起始帧ID。 |
| size | 请求帧数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| SDK_REQUESTING | 90010 | 已在补帧中。 |

Sample Code

```
let beginFrameId = {beginFrameId};
let requestFrameSize = {size};
room.requestFrame(beginFrameId, requestFrameSize);
```

#### sendFrame

| Method |
| --- |
| sendFrame(frameData: string \| string[]): void 发送帧数据。 |

**Parameters**

| Name | Description |
| --- | --- |
| frameData | 帧数据。 |

Sample Code

```
// 需要发送的帧数据
let frameData = 'xxxxxx';
room.sendFrame(frameData);
```

#### startFrameSync

| Method |
| --- |
| startFrameSync(): Promise<void> 开始帧同步。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| PLAYER_NOT_IN_CURRENT_ROOM | 101105 | 玩家不在当前房间中，请重新加入房间。 |
| ROOM_STARTED_FRAME_SYNC | 101114 | 房间已经开始帧同步，请勿重复调用接口。 |

Sample Code

```
room.startFrameSync().then(() => {
  // 开始帧同步成功
}).catch((e) => {
  // 开始帧同步失败
});
```

#### stopFrameSync

| Method |
| --- |
| stopFrameSync(): Promise<void> 结束帧同步。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| PLAYER_NOT_IN_CURRENT_ROOM | 101105 | 玩家不在当前房间中，请重新加入房间。 |
| ROOM_STOPPED_FRAME_SYNC | 101115 | 房间已经停止帧同步，请勿重复调用接口。 |

Sample Code

```
room.stopFrameSync().then(() => {
  // 结束帧同步成功
}).catch((e) => {
  // 结束帧同步失败
});
```

#### update

| Method |
| --- |
| update(): Promise<Room> 玩家获取房间最新信息。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<Room> | 返回Room对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| ROOM_PLAYER_NOT_IN_ROOM | 101101 | 玩家不在房间中。 |
| ROOM_INFO_IS_NOT_EXIST | 101103 | 房间信息不存在，建议重新初始化。 |
| PLAYER_NOT_IN_CURRENT_ROOM | 101105 | 玩家不在当前房间中，无法获取房间信息。 |

Sample Code

```
room.update().then((room) => {
  // 获取玩家房间最新信息成功
}).catch((e) => {
  // 获取玩家房间最新信息失败
});
```

#### updateRoomProperties

| Method |
| --- |
| updateRoomProperties(updateRoomInfo: [UpdateRoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updateroominfo-js-0000002395196017)) 房主更新房间信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| updateRoomInfo | 更新房间的信息。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| ROOM_INFO_IS_NOT_EXIST | 101103 | 房间信息不存在，建议重新初始化。 |
| ROOM_OWNER_AND_PLAYER_MISMATCH | 101109 | 当前玩家不是房主，无权限更新房间信息。 |
| TARGET_OWNER_NOT_IN_ROOM | 101132 | 被转移的新房主不在当前房间。 |

Sample Code

```
let updateRoomInfo = {
  roomName: 'xxxx',
  customRoomProperties: 'xxxx';
  ownerId: 'xxxx';
  isPrivate: 1;
}
room.updateRoomProperties();
```

#### removePlayer

| Method |
| --- |
| removePlayer(playerId: string): Promise<void> 移除房间内玩家，只有房主有权限移除其他玩家。 说明： 当房间在帧同步中时，不能移除房间内玩家。 |

**Parameters**

| Name | Description |
| --- | --- |
| playerId | 被移除出房间的玩家ID。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| ROOM_INFO_IS_NOT_EXIST | 101103 | 房间信息不存在，建议重新初始化。 |
| OWNER_NOT_MATCH_ROOM | 101109 | 当前玩家非房主，无权限移除玩家。 |
| REMOVE_SELF | 101121 | 不能移除自己，请传入正确的玩家ID。 |

Sample Code

```
room.removePlayer(playerId).then(() => {
  // 移除玩家成功，更新room
  room.update().then(() => {
    // 更新room成功后，做相关的游戏处理逻辑
  })
}).catch((e) => {
  // 移除玩家失败
});
```

#### resetRoomFrameId

| Method |
| --- |
| resetRoomFrameId(frameId: number) 重置房间帧同步的起始帧ID。 说明： 在游戏中，应用异常退出（如后台进程被杀等），重新登录并加入房间成功时调用此方法。 |

**Parameters**

| Name | Description |
| --- | --- |
| frameId | 起始帧ID。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| SDK_FRAME_ID_RANGE_ERR | 10003 | 帧ID范围错误，请检查frameId参数有效性。 |

Sample Code

```
room.resetRoomFrameId(0);
```

#### sendToClient

| Method |
| --- |
| sendToClient(sendToClientInfo: [SendToClientInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-sendtoclientinfo-js-0000002361675960)): Promise<void> 发送消息给房间内其他玩家。 |

**Parameters**

| Name | Description |
| --- | --- |
| sendToClientInfo | 发送房间内消息参数。 |

Sample Code

```
let SendToClientInfo = {
   type: 2,
   msg: 'xxxxxx',
   recvPlayerIdList: ['xxx', 'xxx'],
}
room.sendToClient(SendToClientInfo).then(() => {
  // 发送消息成功，做相关的游戏处理逻辑
});
```

#### sendToServer

| Method |
| --- |
| sendToServer(msg: string) 发送消息给实时服务器。 |

**Parameters**

| Name | Description |
| --- | --- |
| msg | 消息，长度最大不超过1024个字符。 |

Sample Code

```
let info = {
   type: 2,
   msg: 'xxxxxx'
};
room.sendToServer(JSON.stringify(info));
```
