---
title: "Room"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-csharp-0000002395196057
fileName: gameobe-room-csharp-0000002395196057
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 核心类"
updated: "2026-10-26 08:59:37"
---
# Room

| Class Info |
| --- |
| public abstract class Room: Base 联机对战房间管理类。 说明： Room类的命名空间为Com.Huawei.Game.Gobes.Room。 |

#### Constructor Summary

| Constructor Name |
| --- |
| public [Room](#section931693334716)(RoomInfo roomInfo): base() 构造Room类的新实例。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| roomId | string | 房间ID，可通过[GetRoomId](#ZH-CN_TOPIC_0000002395196057__p10942142618181)()方法获取。 |
| groupId | string | 队伍ID，可通过[GetGroupId](#ZH-CN_TOPIC_0000002395196057__p1822283717429)()方法获取。 |
| playerId | string | 玩家联机对战账号ID，可通过[GetPlayerId](#ZH-CN_TOPIC_0000002395196057__p18363153964218)()方法获取。 说明： 联机对战服务在初始化后，根据玩家ID为用户玩家生成的联机对战账号ID。 |
| _player | Player | 玩家自己。 |
| [OnJoin](#section55854453495) | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | 加入房间监听。 |
| [OnJoinFailed](#section196461533514) | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 加入房间失败监听。 说明： 此监听已废弃，推荐您使用[OnJoinRoomFailed](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/gameobe-client-csharp-0000001274024625#section15485182951915)回调方法。 |
| [OnConnect](#section2956349133610) | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | websocket连接建立监听。 |
| [OnLeave](#section1050858133816) | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | 离开房间回调。 |
| [OnDismiss](#section490073318389) | Action | 解散房间回调。 |
| [OnDisconnect](#section286065318386) | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | websocket断开连接回调。 |
| [OnStartSyncFrame](#section0844191413392) | Action | 开始帧同步回调。 |
| [OnStopSyncFrame](#section10348135193911) | Action | 停止帧同步回调。 |
| [OnRecvFrame](#section1372111294010) | Action<List<[ServerFrameMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-serverframemessage-csharp-0000002395196117)>> | 接收广播帧数据回调。 |
| [OnRequestFrameError](#section382020334404) | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 请求补帧失败回调。 |
| [OnUpdateCustomStatus](#section1650245654015) | Action<[FramePlayerState](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerstate-csharp-0000002395196125)> | 玩家自定义状态更新回调。 |
| [OnUpdateCustomProperties](#section207321891416) | Action<[FramePlayerProp](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerprop-csharp-0000002361676068)> | 玩家自定义属性更新回调。 |
| [OnRoomPropertiesChange](#section431663616414) | Action<[RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-csharp-0000002395196089)> | 房间信息更新回调。 |
| [OnRecvFromClient](#section857275514412) | Action<[RecvFromClientInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvfromclientinfo-csharp-0000002395196093)> | 接收房间内消息回调。 |
| [OnSendToClientFailed](#section168211213164214) | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 发送房间内消息失败回调。 |
| [OnRecvFromServer](#section16941331124214) | Action<[RecvFromServerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvfromserverinfo-csharp-0000002361676072)> | 接收实时服务器消息广播回调。 |
| [OnSendToServerFailed](#section119571647134215) | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 发送实时消息异常回调。 |
| [OnRoomPropChangeFailed](#section144807613436) | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 更新房间属性失败回调。 |
| [OnRoomPropChangeSuccess](#section114521245104318) | Action | 更新房间属性成功回调。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| void | [Dismiss](#section946412506543)(callback) 解散房间。 |
| void | [Leave](#section1370156105614)(Action<BaseResponse> callback) 离开房间。 |
| void | [Reconnect](#section7567415154414)(callback, playerConfig = null) 房间内重连。 |
| void | [SendRequestFrame](#section155902554211)(beginFrameId, size, callback) 请求补帧。 |
| void | [SendFrame](#section142231447462)(frameData, callback) 发送帧数据。 |
| void | [StartFrameSync](#section1231911283719)(callback) 开始帧同步。 |
| void | [StopFrameSync](#section373813363816)(callback) 结束帧同步。 |
| Room | [Update](#section784813131994)(callback) 获取房间最新信息。 |
| void | [UpdateRoomProperties](#section850868112717)(updateRoomPropertiesConfig, callback) 房主更新房间信息。 |
| void | [ResetRoomFrameId](#section17522125229)(frameId, callback) 重置房间帧同步的起始帧ID。 |
| void | [SendToClient](#section1230116511324)(sendToClientInfo, callback) 发送消息给房间内其他玩家。 |
| void | [SendToServer](#section65851047802)(info, callback) 发送消息给实时服务器。 |

| Methods Inherited from Class Base |  |
| --- | --- |
| Method Name | Description |
| GetRoomId() | 获取roomId。 |
| GetGroupId() | 获取GroupId。 |
| GetPlayerId() | 获取playerId。 |

#### Constructors

#### Room

| Constructor |
| --- |
| public Room([RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-csharp-0000002395196089) roomInfo): base() 构造Room类的新实例。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomInfo | 房间信息。 |

#### Properties

#### OnJoin

| Property |
| --- |
| onJoin(Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)>) 加入房间监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| playerInfo | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | 回调参数。 |

Sample Code

```
Global.Room.OnJoin = OnJoin(playerInfo); // 通过Global类的Room属性获取Room对象，绑定监听事件
void OnJoin(FramePlayerInfo playerInfo) {
    // 加入房间成功
}
```

#### OnJoinFailed

| Property |
| --- |
| OnJoinFailed(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)>) 加入房间失败监听。 说明： 此监听已废弃，推荐您使用[OnJoinRoomFailed](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-csharp-0000002361516112#section15485182951915)回调方法。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| response | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 回调参数。 |

Sample Code

```
Global.Room.OnJoinFailed= OnJoinFailed(response); // 通过Global类的Room属性获取Room对象，绑定监听事件
void OnJoinFailed(BaseResponseresponse) {
    // 加入房间失败
}
```

#### OnConnect

| Property |
| --- |
| OnConnect(Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)>) websocket连接建立监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| playerInfo | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | 回调参数。 |

Sample Code

```
Global.Room.OnConnect= OnConnect(playerInfo); // 通过Global类的Room属性获取Room对象，绑定监听事件
void OnConnect(FramePlayerInfo playerInfo) {
    // 建立连接成功，无须监听
}
```

#### OnLeave

| Property |
| --- |
| OnLeave(Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)>) 离开房间回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| playerInfo | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | 回调参数。 |

Sample Code

```
Global.Room.OnLeave= OnLeave(playerInfo); // 通过Global类的Room属性获取Room对象，绑定监听事件
void OnLeave(FramePlayerInfo playerInfo) {
    if (Global.playerId == playerInfo.PlayerId) {
        // 该玩家离开房间，页面跳转
    } else {
        // 其他玩家离开房间，处理游戏逻辑
    }
}
```

#### OnDismiss

| Property |
| --- |
| OnDismiss(Action) 解散房间回调。 |

Sample Code

```
Global.Room.OnDismiss = () => {
    // 房间解散，处理游戏逻辑
}
```

#### OnDisconnect

| Property |
| --- |
| OnDisconnect(Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)>) websocket断开连接回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| playerInfo | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | 回调参数。 |

Sample Code

```
Global.Room.OnDisconnect= OnDisconnect(playerInfo); // 通过Global类的Room属性获取Room对象，绑定监听事件
void OnDisconnect(FramePlayerInfo playerInfo) {
if (Global.playerId == playerInfo.PlayerId)
{
	// 该玩家断开连接，处理游戏逻辑
}else
 {
   // 其他玩家断开连接，处理游戏逻辑
}
```

#### OnStartSyncFrame

| Property |
| --- |
| OnStartSyncFrame(Action) 开始帧同步回调。 |

Sample Code

```
Global.Room.OnStartSyncFrame = () => OnStartFrameSync();

private void OnStartFrameSync(){
  // 游戏开始帧同步，处理游戏逻辑
}
```

#### OnStopSyncFrame

| Property |
| --- |
| OnStopSyncFrame(Action) 停止帧同步回调。 |

Sample Code

```
Global.Room.OnStopSyncFrame= () => OnStopSyncFrame();

private void OnStopSyncFrame(){
  // 游戏停止帧同步，处理游戏逻辑
}
```

#### OnRecvFrame

| Property |
| --- |
| OnRecvFrame(Action<List<[ServerFrameMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-serverframemessage-csharp-0000002395196117)>>) 接收广播帧数据回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| frame | Action<List<[ServerFrameMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-serverframemessage-csharp-0000002395196117)>> | 回调参数。 |

Sample Code

```
Global.Room.OnRecvFrame = frames => OnRecvFrame(frames);

void OnRecvFrame(List<ServerFrameMessage> frames)
{
    // 接收到帧数据，处理帧数据
}
```

#### OnRequestFrameError

| Property |
| --- |
| OnRequestFrameError(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)>) 请求补帧失败回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| response | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 回调参数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| SDK_AUTO_REQUEST_FRAME_FAILED | 10002 | 自动补帧失败，请尝试重置帧ID后重试，具体可参考[补帧解决方案](https://developer.huawei.com/consumer/cn/forum/topic/0203938839802960035?fid=0101271690375130218)。 |
| ROOM_NOT_START_FRAME_SYNC | 102003 | 房间未开始帧同步，请先开始帧同步。 |
| REQUEST_FRAME_NUMBER_OVERRUN | 102014 | 请求帧数量超限，请减小请求的帧数量。 |

Sample Code

```
Global.Room.OnRequestFrameError = response => OnRequestFrameError(response);

void OnRequestFrameError(BaseResponse response)
{
    // 请求补帧失败，尝试重连
}
```

#### OnUpdateCustomStatus

| Property |
| --- |
| OnUpdateCustomStatus(Action<[FramePlayerState](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerstate-csharp-0000002395196125)>) 更新玩家自定义状态回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| state | Action<[FramePlayerState](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerstate-csharp-0000002395196125)> | 回调参数。 |

Sample Code

```
Global.Room.OnUpdateCustomStatus= state=> OnUpdateCustomStatus(state);

void OnUpdateCustomStatus(FramePlayerState framePlayerState )
{
    // 更新玩家自定义状态
}
```

#### OnUpdateCustomProperties

| Property |
| --- |
| OnUpdateCustomProperties(Action<[FramePlayerProp](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerprop-csharp-0000002361676068)>) 更新玩家自定义属性。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| prop | Action<[FramePlayerProp](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerprop-csharp-0000002361676068)> | 回调参数。 |

Sample Code

```
Global.Room.OnUpdateCustomProperties= prop=> OnUpdateCustomProperties(prop);

void OnUpdateCustomProperties(FramePlayerProp framePlayerProp)
{
    // 更新玩家自定义属性
}
```

#### OnRoomPropertiesChange

| Property |
| --- |
| OnRoomPropertiesChange(Action<[RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-csharp-0000002395196089)>) 更新房间自定义属性。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| room | Action<[RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-csharp-0000002395196089)> | 回调参数。 |

Sample Code

```
Global.Room.OnRoomPropertiesChange= room => OnRoomPropertiesChange(room);

void OnRoomPropertiesChange(RoomInfo roomInfo)
{
    // 更新房间自定义属性
}
```

#### OnRecvFromClient

| Property |
| --- |
| OnRecvFromClient(Action<[RecvFromClientInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvfromclientinfo-csharp-0000002395196093)>) 接收房间内消息回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| clientInfo | Action<[RecvFromClientInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvfromclientinfo-csharp-0000002395196093)> | 回调参数。 |

Sample Code

```
Global.Room.OnRecvFromClient= room => OnRecvFromClient(room);

void OnRecvFromClient(RecvFromClientInfo recvFromClientInfo)
{
    // 处理房间内消息
}
```

#### OnSendToClientFailed

| Property |
| --- |
| OnSendToClientFailed(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)>) 发送房间内消息失败回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| response | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 回调参数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| INVALID_MESSAGE | 102016 | 不合法的即时消息，请检查Room.SendToClient接口的消息入参。 |
| NO_VALID_TARGET_PLAYER | 102017 | 没有已连接的目的玩家（玩家均已掉线）。 |
| INVALID_MESSAGE_LENGTH | 102018 | 消息长度不合法，请校验消息长度。 |

Sample Code

```
Global.Room.OnSendToClientFailed= response => OnSendToClientFailed(response );

void OnRecvFromClient(BaseResponse response )
{
    // 处理发送房间内消息失败回调
}
```

#### OnRecvFromServer

| Property |
| --- |
| OnRecvFromServer(Action<[RecvFromServerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvfromserverinfo-csharp-0000002361676072)>) 接收实时服务器消息回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| serverInfo | Action<[RecvFromServerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recvfromserverinfo-csharp-0000002361676072)> | 回调参数。 |

Sample Code

```
Global.Room.OnRecvFromServer= serverInfo=> OnRecvFromServer(serverInfo);

void OnRecvFromClient(RecvFromServerInfo recvFromServerInfo)
{
    // 处理实时服务器消息
}
```

#### OnSendToServerFailed

| Property |
| --- |
| OnSendToServerFailed(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)>) 发送实时消息异常回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| response | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 回调参数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| INVALID_MESSAGE_LENGTH | 102018 | 消息长度不合法，请校验[Room.SendToServer](#section65851047802)接口中的消息长度。 |
| INVOKE_WISE_FUNCTION_FAILED | 105004 | 调用实时服务器失败，请检查实时服务器日志。 |

Sample Code

```
Global.Room.OnSendToServerFailed= response => OnSendToServerFailed(serverInfo);

void OnSendToServerFailed(BaseResponse response)
{
    // 处理实时消息异常回调
}
```

#### OnRoomPropChangeFailed

| Property |
| --- |
| OnRoomPropChangeFailed(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)>) 更新房间属性失败回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| response | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 回调参数。 |

Sample Code

```
Global.Room.OnRoomPropChangeFailed= response => OnRoomPropChangeFailed(serverInfo);

void OnRoomPropChangeFailed(BaseResponse response)
{
    // 处理更新房间属性失败回调
}
```

#### OnRoomPropChangeSuccess

| Property |
| --- |
| OnRoomPropChangeSuccess(Action) 更新房间属性成功回调。 |

Sample Code

```
Global.Room.OnRoomPropChangeSuccess= ()=> OnRoomPropChangeSuccess();

void OnRoomPropChangeSuccess()
{
    // 处理更新房间属性成功回调
}
```

#### Methods

#### Dismiss

| Method |
| --- |
| public void Dismiss(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 解散房间，仅房主可操作。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |

Sample Code

```
Global.Room.Dismiss(res =>
{
    if (res.RtnCode == 0)
    {
        // 解散房间成功，处理游戏逻辑
    } else {
        // 解散房间失败，处理游戏逻辑
    }
})
```

#### Leave

| Method |
| --- |
| public void Leave(Action<BaseResponse> callback) 离开房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |

Sample Code

```
Global.Room.Leave(res =>
{
    if (res.RtnCode == 0)
    {
        // 离开房间成功，处理游戏逻辑
    } else {
        // 离开房间失败，处理游戏逻辑
    }
})
```

#### Reconnect

| Method |
| --- |
| public void Reconnect(Action<[JoinRoomBaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-joinroombaseresponse-csharp-0000002361516172)> callback, [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-csharp-0000002361516136) playerConfig = null) 房间内重新连接。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |
| playerConfig | 玩家信息配置，选填，默认为null。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| JOIN_OR_CREATE_ROOM_FAILED | 91001 | 网络异常，请稍后重试。 |
| SDK_NOT_IN_ROOM | 90002 | 玩家不在房间中。 |

Sample Code

```
Global.Room.Reconnect(res =>
{
    if (res.RtnCode == 0)
    {
    // 玩家重连成功，处理游戏逻辑
    } else {
    // 玩家重连失败，处理游戏逻辑
    }
})
```

#### SendRequestFrame

| Method |
| --- |
| public void SendRequestFrame(int beginFrameId, int size, Action<int> callback) 请求补帧。 注意： 当发生帧数据丢失时，如果使用SDK的自动补帧能力，玩家则无需再调用此接口手动请求补帧，否则会发生冲突。 |

**Parameters**

| Name | Description |
| --- | --- |
| beginFrameId | 起始帧ID。 |
| size | 请求帧数。 |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| SDK_REQUESTING | 90010 | 已在补帧中。 |

Sample Code

```
int beginFrameId = 0;
int size =100;

Global.Room.SendRequestFrame(beginFrameId ,size ,res =>
{
    if (res.RtnCode == 0)
    {
        // 请求补帧成功，处理游戏逻辑
    } else {
        // 请求补帧失败，处理游戏逻辑
    }
})
```

#### SendFrame

| Method |
| --- |
| public void SendFrame(string[] frameData, Action<int> callback) 发送帧数据。 |

**Parameters**

| Name | Description |
| --- | --- |
| frameData | 帧数据。 |
| callback | 回调函数。 |

Sample Code

```
CollisionFrameList<FrameSync.CollisionFrameData>.CollisionFrameData<FrameSync.CollisionFrameData> collisionFrameData =
new CollisionFrameList<FrameSync.CollisionFrameData>.CollisionFrameData<FrameSync.CollisionFrameData>();
collisionFrameData.state = new FrameSync.CollisionFrameData();
collisionFrameData.bulletId = bulletId;
string frameData = CommonUtils.JsonSerializer(collisionFrameData);
string[] frameDatas = new string[] { frameData };
Global.Room.SendFrame(frameDatas, response => {});
```

#### StartFrameSync

| Method |
| --- |
| public void StartFrameSync(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 开始帧同步。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| PLAYER_NOT_IN_CURRENT_ROOM | 101105 | 玩家不在当前房间中，请重新加入房间。 |
| ROOM_STARTED_FRAME_SYNC | 101114 | 房间已经开始帧同步，请勿重复调用接口。 |

Sample Code

```
Global.Room.StartFrameSync(res =>
{
    if (res.RtnCode == 0)
    {
        // 开始帧同步成功，处理游戏逻辑
    } else {
        // 开始帧同步失败，处理游戏逻辑
    }
})
```

#### StopFrameSync

| Method |
| --- |
| public void StopFrameSync(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 结束帧同步。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| PLAYER_NOT_IN_CURRENT_ROOM | 101105 | 玩家不在当前房间中，请重新加入房间。 |
| ROOM_STOPPED_FRAME_SYNC | 101115 | 房间已经停止帧同步，请勿重复调用接口。 |

Sample Code

```
Global.Room.StopFrameSync(res =>
{
    if (res.RtnCode == 0)
    {
        // 结束帧同步成功，处理游戏逻辑
    } else {
        // 结束帧同步失败，处理游戏逻辑
    }
})
```

#### Update

| Method |
| --- |
| public Room Update(Action<[GetRoomBaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-getroombaseresponse-csharp-0000002361516176)> callback) 获取房间最新信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| Room | 返回Room对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| ROOM_PLAYER_NOT_IN_ROOM | 101101 | 玩家不在房间中。 |
| ROOM_INFO_IS_NOT_EXIST | 101103 | 房间信息不存在，建议重新初始化。 |
| PLAYER_NOT_IN_CURRENT_ROOM | 101105 | 玩家不在当前房间中，无法获取房间信息。 |

Sample Code

```
Global.Room.Update(res =>
{
    if (res.RtnCode == 0)
    {
    // 获取房间最新信息成功，处理游戏逻辑
    } else {
    // 获取房间最新信息失败，处理游戏逻辑
    }
})
```

#### UpdateRoomProperties

| Method |
| --- |
| public void UpdateRoomProperties([UpdateRoomPropertiesConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updateroompropertiesconfig-csharp-0000002395355993) updateConfig, Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 房主更新房间信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| updateConfig | 更新的房间信息。 |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| ROOM_INFO_IS_NOT_EXIST | 101103 | 房间信息不存在，建议重新初始化。 |
| ROOM_OWNER_AND_PLAYER_MISMATCH | 101109 | 当前玩家不是房主，无权限更新房间信息。 |
| TARGET_OWNER_NOT_IN_ROOM | 101132 | 被转移的新房主不在当前房间。 |

Sample Code

```
UpdateRoomPropertiesConfig updateRoomProperties = new UpdateRoomPropertiesConfig
	{
		CustomRoomProperties = data
	};

Global.Room.UpdateRoomProperties(updateRoomProperties ,res =>
{
    if (res.RtnCode == 0)
    {
        // 房主更新房间信息成功，处理游戏逻辑
    } else {
        // 房主更新房间信息失败，处理游戏逻辑
    }
})
```

#### ResetRoomFrameId

| Method |
| --- |
| public void ResetRoomFrameId(int frameId, Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 重置房间帧同步的起始帧ID。 说明： 在游戏中，应用异常退出（如后台进程被杀等），重新登录并加入房间成功时调用此方法。 |

**Parameters**

| Name | Description |
| --- | --- |
| frameId | 起始帧ID。 |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| SDK_FRAME_ID_RANGE_ERR | 10003 | 帧ID范围错误，请检查frameId参数有效性。 |

Sample Code

```
int frameId = 0;

Global.Room.ResetRoomFrameId(frameId ,res =>
{
    if (res.RtnCode == 0)
    {
        // 重置房间帧同步ID成功，处理游戏逻辑
    } else {
        // 重置房间帧同步ID失败，处理游戏逻辑
    }
})
```

#### SendToClient

| Method |
| --- |
| public void SendToClient([SendToClientInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-sendtoclientinfo-csharp-0000002361516148) sendToClientInfo, Action<int> callback) 发送消息给房间内其他玩家。 |

**Parameters**

| Name | Description |
| --- | --- |
| sendToClientInfo | 房间内消息参数。 |
| callback | 回调函数。 |

Sample Code

```
SendToClientInfo sendToClientInfo = new SendToClientInfo()
{
   Type = 1,
   Msg = "",
   RecvPlayerIdList = {}
};
Global.Room.SendToClient(sendToClientInfo,res =>
{
    if (res == 0)
    {
        // 发送消息成功，处理游戏逻辑
    } else {
        // 发送消息失败，处理游戏逻辑
    }
})
```

#### SendToServer

| Method |
| --- |
| public void SendToServer([SendToServerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-sendtoserverinfo-csharp-0000002395196129) info, Action<int> callback) 发送消息给实时服务器。 |

**Parameters**

| Name | Description |
| --- | --- |
| info | 消息内容。 |
| callback | 回调函数。 |

Sample Code

```
sendToServerInfo sendToServerInfo = new sendToServerInfo()
{
   Msg = ""
};

Global.Room.SendToServer(sendToServerInfo,res =>
{
    if (res == 0)
    {
        // 发送消息成功，处理游戏逻辑
    }else{
        // 发送消息失败，处理游戏逻辑
    }
})
```
