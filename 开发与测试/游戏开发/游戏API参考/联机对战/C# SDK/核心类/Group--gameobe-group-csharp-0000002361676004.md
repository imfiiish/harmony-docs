---
title: "Group"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-csharp-0000002361676004
fileName: gameobe-group-csharp-0000002361676004
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 核心类"
updated: "2026-10-26 08:59:38"
---
# Group

| Class Info |
| --- |
| public class Group: Base 联机对战队伍管理类。 说明： Group类的命名空间为Com.Huawei.Game.Gobes.Group。 |

#### Constructor Summary

| Constructor Name |
| --- |
| public Group(Client client, GroupInfo groupInfo): base() 构造Group类的新实例。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| roomId | string | 房间ID，可通过[GetRoomId](#ZH-CN_TOPIC_0000002361676004__p10942142618181)()方法获取。 |
| groupId | string | 队伍ID，可通过[GetGroupId](#ZH-CN_TOPIC_0000002361676004__p7604179195614)()方法获取。 |
| playerId | string | 玩家联机对战账号ID，可通过[GetPlayerId](#ZH-CN_TOPIC_0000002361676004__p78361312105617)()方法获取。 说明： 联机对战服务在初始化后，根据玩家ID为用户玩家生成的联机对战账号ID。 |
| [OnMatchStart](#section12310133520492) | Action | 组队开始匹配监听。 |
| [OnJoin](#section1173125014478) | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | 加入队伍监听。 |
| [OnLeave](#section17101430134817) | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | 离开队伍监听。 |
| [OnDismiss](#section736684817488) | Action | 解散队伍监听。 |
| [OnUpdate](#section24946520496) | Action<[GroupInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-groupinfo-csharp-0000002395355997)> | 更新队伍信息监听。 |
| [OnDisconnect](#section286065318386) | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | websocket断开连接回调。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| Group | [GetGroupDetail](#section13774175719619)(callback) 队伍信息查询。 |
| void | [Leave](#section121060521506)(leaveGroupConfig, callback) 离开队伍。 |
| void | [RemovePlayer](#section73641413195318)(removeGroupConfig, callback) 移除队伍内玩家。 |
| void | [Dismiss](#section464518406420)(dismissGroupConfig, callback) 解散队伍。 |
| Group | [ModifyGroup](#section149471253318)(modifyGroupConfig, callback) 修改队伍信息。 |
| void | [Reconnect](#section7567415154414)(playerConfig, callback) 小队内重新连接。 |

| Methods Inherited from Class Base |  |
| --- | --- |
| Method Name | Description |
| GetRoomId() | 获取roomId。 |
| GetGroupId() | 获取groupId。 |
| GetPlayerId() | 获取playerId。 |

#### Constructors

#### constructor

| Constructor |
| --- |
| public Group([Client](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-csharp-0000002361516112) client, [GroupInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-groupinfo-csharp-0000002395355997) groupInfo): base() 构造Group类的新实例。 |

**Parameters**

| Name | Description |
| --- | --- |
| client | Client对象实例。 |
| groupInfo | 队伍信息。 |

#### Properties

#### OnMatchStart

| Property |
| --- |
| OnMatchStart(Action) 组队开始匹配监听。 |

Sample Code

```
Global.group.OnMatchStart= () =>
{
	// 组队开始，处理游戏逻辑
}
```

#### OnJoin

| Property |
| --- |
| OnJoin(Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)>) 加入队伍监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| serverEvent | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | 回调参数。 |

Sample Code

```
Global.group.OnJoin= (playerInfo) =>
{
	// 玩家加入小队，处理游戏逻辑
}
```

#### OnLeave

| Property |
| --- |
| OnLeave(Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)>) 离开队伍监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| serverEvent | Action<[FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-csharp-0000002395356021)> | 回调参数。 |

Sample Code

```
Global.group.OnLeave= (playerInfo) =>
{
	// 玩家离开小队，处理游戏逻辑
}
```

#### OnDismiss

| Property |
| --- |
| OnDismiss(Action) 解散队伍监听。 |

Sample Code

```
Global.group.OnDismiss= () =>
{
	// 小队解散，处理游戏逻辑
}
```

#### OnUpdate

| Property |
| --- |
| OnUpdate(Action<[GroupInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-groupinfo-csharp-0000002395355997)>) 更新队伍监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| serverEvent | Action<[GroupInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-groupinfo-csharp-0000002395355997)> | 回调参数。 |

Sample Code

```
Global.group.OnUpdate= (groupInfo) =>
{
	// 小队更新，处理游戏逻辑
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
Global.group.OnDisconnect= OnDisconnect(playerInfo); // 通过Global类的Room属性获取Room对象，绑定监听事件
void OnDisconnect(FramePlayerInfo playerInfo) {
if (Global.playerId == playerInfo.PlayerId)
{
    // 该玩家断开连接，处理游戏逻辑
}else
{
    // 其他玩家断开连接，处理游戏逻辑
}
```

#### Methods

#### GetGroupDetail

| Method |
| --- |
| public Group GetGroupDetail(Action<[CreateGroupBaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-creategroupbaseresponse-csharp-0000002361676052)> callback) 队伍信息查询。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| Group | 返回Group对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| PLAYER_NOT_IN_CURRENT_GROUP | 101201 | 玩家不在队伍内。 |
| GROUP_NOT_EXIST | 101202 | 队伍不存在。 |

Sample Code

```
Global.group.GetGroupDetail(response => {
if (response.RtnCode == 0)
{
    // 队伍信息查询成功，处理游戏逻辑
} else {
    // 队伍信息查询失败，处理游戏逻辑
}
})
```

#### Leave

| Method |
| --- |
| public void Leave([LeaveGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-leavegroupconfig-csharp-0000002395196077) leaveGroupConfig, Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 离开队伍。 |

**Parameters**

| Name | Description |
| --- | --- |
| leaveGroupConfig | 离开队伍信息。 |
| callback | 回调函数。 |

Sample Code

```
LeaveGroupConfig leaveGroupConfig = new LeaveGroupConfig
{
	GroupId = Global.group.GetGroupId()
};

Global.group.Leave(leaveGroupConfig ,response => {
if (response.RtnCode == 0)
{
    // 离开队伍成功，处理游戏逻辑
} else {
    // 离开队伍失败，处理游戏逻辑
}
})
```

#### RemovePlayer

| Method |
| --- |
| public void RemovePlayer([RemoveGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-removegroupconfig-csharp-0000002395196097) removeGroupConfig, Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 移除队伍内玩家，仅队长可操作。 |

**Parameters**

| Name | Description |
| --- | --- |
| removeGroupConfig | 移除出队伍信息。 |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| OWNER_NOT_MATCH_GROUP | 101204 | 非队长玩家无权限移除玩家，请检查玩家权限。 |

Sample Code

```
RemoveGroupConfig removeGroupConfig= new RemoveGroupConfig
{
	GroupId = Global.group.GetGroupId(),
        PlayerId = Global.playerId
};

Global.group.RemovePlayer(removeGroupConfig,response => {
if (response.RtnCode == 0)
{
    // 移除队伍内玩家成功，处理游戏逻辑
} else {
    // 移除队伍内玩家失败，处理游戏逻辑
}
})
```

#### Dismiss

| Method |
| --- |
| public void Dismiss([DismissGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-dismissgroupconfig-csharp-0000002361676024) dismissGroupConfig, Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 解散队伍，仅队长可操作。 |

**Parameters**

| Name | Description |
| --- | --- |
| dismissGroupConfig | 解散队伍信息。 |
| callback | 回调函数。 |

Sample Code

```
DismissGroupConfig dismissGroupConfig = new DismissGroupConfig 
{
	GroupId = Global.group.GetGroupId(),
};

Global.group.Dismiss(dismissGroupConfig ,response => {
if (response.RtnCode == 0)
{
    // 解散队伍成功，处理游戏逻辑
} else {
    // 解散队伍失败，处理游戏逻辑
}
})
```

#### ModifyGroup

| Method |
| --- |
| public Group ModifyGroup([ModifyGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-modifygroupconfig-csharp-0000002361516156) modifyGroupConfig, Action<[CreateGroupBaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-creategroupbaseresponse-csharp-0000002361676052)> callback) 修改队伍信息，仅队长可操作。 |

**Parameters**

| Name | Description |
| --- | --- |
| modifyGroupConfig | 修改后的队伍信息。 |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| Group | 返回Group对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| PLAYER_NOT_IN_CURRENT_GROUP | 101201 | 玩家不在队伍内。 |
| GROUP_NOT_EXIST | 101202 | 队伍不存在。 |
| OWNER_NOT_MATCH_GROUP | 101204 | 非队长玩家无权限更新队伍信息，请检查玩家权限。 |
| NEW_PLAYER_NOT_IN_GROUP | 101208 | 玩家修改队伍信息时，指定的新队长不在当前队伍。 |

Sample Code

```
ModifyGroupConfig modifyGroupConfig = new ModifyGroupConfig()
{
	GroupId = Global.group.GetGroupId(),
	GroupName = "",
	OwnerId = "",
	CustomGroupProperties = "",
	IsLock = 0
};

Global.group.ModifyGroup(dismissGroupConfig ,response => {
if (response.RtnCode == 0)
{
    // 修改队伍信息成功，处理游戏逻辑
} else {
    // 修改队伍信息失败，处理游戏逻辑
}
})
```

#### Reconnect

| Method |
| --- |
| public void Reconnect(Action<CreateGroupBaseResponse> callback, [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-csharp-0000002361516136) playerConfig = null) 小队内重新连接。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |
| playerConfig | 玩家信息配置，选填，默认为null。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| GROUP_IS_LOCK | 101205 | 当前小队被锁定。 |
| GROUP_IS_FULL | 101206 | 小队已达到人数上限。 |
| GROUP_NOT_EXIST | 101202 | 小队不存在。 |

Sample Code

```
Global.Group.Reconnect(res =>
{
    if (res.RtnCode == 0)
    {
    // 玩家重连成功，处理游戏逻辑
    } else {
    // 玩家重连失败，处理游戏逻辑
    }
})
```
