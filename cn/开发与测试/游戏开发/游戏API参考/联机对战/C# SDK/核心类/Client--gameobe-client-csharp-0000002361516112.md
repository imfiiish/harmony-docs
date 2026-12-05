---
title: "Client"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-csharp-0000002361516112
fileName: gameobe-client-csharp-0000002361516112
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 核心类"
updated: "2026-10-26 08:59:36"
---
# Client

| Class Info |
| --- |
| public class Client: Base 联机对战客户端构造类。 说明： Client类的命名空间为Com.Huawei.Game.Gobes。 |

#### Constructor Summary

| Constructor Name |
| --- |
| public Client(ClientConfig clientConfig): base() 创建联机对战SDK客户端。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| appId | string | 应用ID，可通过[GetAppId](#ZH-CN_TOPIC_0000002361516112__p10942142618181)()方法获取。 |
| clientId | string | 客户端ID，可通过[GetClientId](#ZH-CN_TOPIC_0000002361516112__p139701256218)()方法获取。 说明： 您可登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理” 获取客户端ID中的“Client ID"信息。 |
| clientSecret | string | 客户端密钥，可通过[GetClientSecret](#ZH-CN_TOPIC_0000002361516112__p094611715312)()方法获取。 说明： 您可登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理” 获取客户端ID中的“Client Secret"信息。 |
| roomId | string | 房间ID，可通过[GetRoomId](#ZH-CN_TOPIC_0000002361516112__p46091222123114)()方法获取。 |
| groupId | string | 队伍ID，可通过[GetGroupId](#ZH-CN_TOPIC_0000002361516112__p1501736103111)()方法获取。 |
| openId | string | 玩家ID，可通过[GetOpenId](#ZH-CN_TOPIC_0000002361516112__p15691350133116)()方法获取。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |
| playerId | string | 玩家联机对战账号ID，可通过[GetPlayerId](#ZH-CN_TOPIC_0000002361516112__p8907175317312)()方法获取。 说明： 联机对战服务在初始化后，根据玩家ID为玩家生成的联机对战账号ID。 |
| lastRoomId | string | 上次断线的房间ID，可通过[GetLastRoomId](#ZH-CN_TOPIC_0000002361516112__p10932216123216)()方法获取。 说明： 当玩家登录时，lastRoomId由服务端返回，并更新其值。当玩家创建房间、加入房间或匹配房间后，lastRoomId会更新为当前的房间ID。当玩家离开房间或解散房间后，lastRoomId会置空。 |
| lastGroupId | string | 上次断线的队伍ID，可通过[GetLastGroupId()](#ZH-CN_TOPIC_0000002361516112__p4924871514)方法获取。 说明： 当玩家登录时，lastGroupId由服务端返回，并更新其值。当玩家创建或加入队伍，lastGroupId会更新为当前的队伍ID。当玩家离开或解散队伍后，lastGroupId会置空。 |
| room | [Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-csharp-0000002395196057) \| null | 对应房间实例。 |
| group | [Group](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-csharp-0000002361676004) \| null | 对应队伍实例。 |
| [OnInitResult](#section55854453495) | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 初始化结果回调。 |
| [OnMatch](#section10313116544) | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 匹配结果回调。 |
| [OnJoinRoomFailed](#section15485182951915) | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 创建或加入房间失败回调。 |
| [OnKickOff](#section14221182915500) | Action | 多端登录离线监听。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| Client | [Init](#section138221670168)() 初始化客户端。 |
| void | [Destroy](#section157274915581)() 销毁Client实例。 |
| Room | [CreateRoom](#section1155613935519)(createRoomConfig, playerConfig, callback) 创建房间。 |
| Client | [DismissRoom](#section13581121510355)(callback) 解散房间。 |
| Room | [JoinRoom](#section13774175719619)(joinRoomConfig, playerConfig, callback) 根据房间身份标识（房间ID或者房间短码）加入房间。 |
| void | [GetAvailableRooms](#section660183871119)(getAvailableRoomsConfig, callback) 获取匹配房间列表。 |
| void | [MatchRoom](#section13662031171719)(matchRoomConfig, playerConfig, callback) 房间匹配。 |
| void | [LeaveRoom](#section23571739153810)(callback) 离开房间。 |
| Group | [CreateGroup](#section3919150142914)(createGroupConfig, callback) 创建队伍。 |
| Group | [JoinGroup](#section1685415211)(joinGroupConfig, callback) 根据队伍ID加入队伍。 |
| Client | [LeaveGroup](#section615091416618)(leaveGroupConfig, callback) 离开队伍。 |
| Client | [DismissGroup](#section616118548720)(dismissGroupConfig, callback) 解散队伍。 |
| void | [MatchGroup](#section3470101083815)(matchGroupConfig, playerConfig, callback) 组队匹配。 |
| void | [MatchPlayer](#section28079912514)(matchPlayerConfig, playerConfig, callback) 在线匹配。 |
| void | [CancelMatch](#section1264255114913)(callback) 取消匹配。 |
| void | [RemovePlayer](#section841062718417)(RemovePlayerConfig, callback) 踢出房间内的玩家。 |
| void | [QueryRecordList](#section53295396416)(callback, offset, limit) 查询所有对战记录的列表信息。 |
| void | [QueryRecordInfoById](#section860906104)(id, callback) 根据对战记录ID查询对战详情。 |
| void | [ResetRoomFrameId](#section17522125229)(frameId, callback) 重置房间帧同步的起始帧ID。 |

| Methods Inherited from Class Base |  |
| --- | --- |
| Method Name | Description |
| GetAppId() | 获取appId。 |
| GetClientId() | 获取clientId。 |
| GetClientSecret() | 获取clientSecret。 |
| GetRoomId() | 获取roomId。 |
| GetGroupId() | 获取groupId。 |
| GetOpenId() | 获取openId。 |
| GetPlayerId() | 获取playerId。 |
| GetLastRoomId() | 获取lastRoomId。 |
| GetLastGroupId() | 获取lastGroupId。 |

#### Constructors

#### Client

| Constructor |
| --- |
| public Client([ClientConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-clientconfig-csharp-0000002361516120) clientConfig): base() 创建联机对战SDK客户端。 |

**Parameters**

| Name | Description |
| --- | --- |
| clientConfig | 创建客户端参数。 |

#### Properties

#### OnInitResult

| Property |
| --- |
| OnInitResult(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 初始化结果监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| response | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 回调参数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| LOGIN_BUSY | 103001 | 建链请求超过流控值，请重新加入房间。 |
| CONNECTIONS_EXCEED_MAX | 103006 | 超过最大连接数，请联系华为技术支持。 |

Sample Code

```
Global.client.Init();

// 开始初始化，客户端监听OnInitResult回调获取初始化结果
Global.client.OnInitResult = response=>{
if (response.RtnCode == 0){
     // 初始化成功
  }else{
    // 初始化求失败，重新初始化或联系华为技术支持
  }
}
```

#### OnMatch

| Property |
| --- |
| OnMatch(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)>) 匹配结果监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| response | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 回调参数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| PLAYER_MATCH_FAILED | 104201 | 在线匹配失败，请重新发起匹配。 |
| PLAYER_MATCH_TIMEOUT | 104203 | 在线匹配超时，请稍后重试。如问题仍未解决，请联系华为技术支持。 |
| PLAYER_MATCH_CANCELED | 104205 | 匹配已取消成功。 |
| PLAYER_MATCH_INVALID_TEAM | 104209 | 玩家想要加入的队伍不存在。 |
| PLAYER_NOT_IN_MATCH | 104211 | 查询匹配结果时，玩家已不在匹配中，请重新发起匹配。 |

Sample Code

```
client.OnMatch = response =>{
	if ((int) ErrorCode.PLAYER_MATCH_CANCELED == response.RtnCode) {
		// 匹配取消
	}
	else if ((int) ErrorCode.COMMON_OK == response.RtnCode || 
			 (int) ErrorCode.PLAYER_MATCH_CANCEL_WHEN_SUCCESS == response.RtnCode) 
	{
		// 匹配成功
	}
	else
        {
		// 匹配超时等其他匹配异常
	}
}
```

#### OnJoinRoomFailed

| Property |
| --- |
| OnJoinRoomFailed(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)>) 创建或加入房间失败回调。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| response | Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> | 回调参数。 |

Sample Code

```
client.OnJoinRoomFailed = (res) => {
    // 加入房间失败通知
};
```

#### OnKickOff

| Property |
| --- |
| OnKickOff(Action) 多端登录离线监听。 |

Sample Code

```
client.OnKickOff = () => {
    // 多端登录离线通知
};
```

#### Methods

#### Init

| Method |
| --- |
| public Client Init() 初始化客户端。 |

**Return**

| Name | Description |
| --- | --- |
| Client | 返回Client对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| GET_ACCESS_TOKEN_ERR | 95001 | 初始化请求获取Token失败，请检查Client对象中设置的clientId和clientSecret是否正确。 |
| AUTHENTICATION_FAILED | 2 | 初始化请求鉴权失败，请检查Client对象中设置的相关参数是否准确。 appId和clientId的对应关系是否准确。accessToken的有效性。检查联机对战服务是否开通。如果开启了安全加固特性，检查签名信息有效性。 |

Sample Code

```
ClientConfig clientConfig = new ClientConfig(){
      ClientAppId = "",
      ClientOpenId = "",
      ClientId = "",
      ClientSecret = "",
      AccessToken = ""
};
Global.Client = new Client(clientConfig);
Global.client.Init();
```

#### Destroy

| Method |
| --- |
| public void Destroy() 销毁Client实例。 说明： 退出应用时调用此方法。 |

Sample Code

```
Application.quitting += ()=> Client.Destroy();
```

#### CreateRoom

| Method |
| --- |
| public Room CreateRoom([CreateRoomConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-createroomconfig-csharp-0000002395355969) createRoomConfig, [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-csharp-0000002361516136) playerConfig, Action<[CreateRoomBaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-createroombaseresponse-csharp-0000002395356005)> callback) 创建房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| createRoomConfig | 房间信息参数。 |
| playerConfig | 选填，玩家信息参数。 |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| [Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-csharp-0000002395196057) | 返回Room对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| JOIN_OR_CREATE_ROOM_FAILED | 91001 | 网络异常，请稍后重试。 |
| MAX_PLAYERS_TOO_LARGE_OR_NEGATIVE | 101113 | 最大玩家数超过限制或者为负数，请检查maxPlayers参数设置是否准确。 |
| TOO_MANY_MATCHING_PARAMETERS | 101123 | 自定义匹配参数matchParams包含的匹配规则超过最大长度，请设置合理的matchParams参数。 |
| ONLINE_USERS_EXCEED_MAX | 101135 | 当前游戏同一时刻在线的玩家超过上限。 |

Sample Code

```
Global.client.CreateRoom(createRoomConfig, playerConfig, response => {
	if (response.RtnCode != 0)
	{
		return;
	}
        Global.Room = response.Room; // 将创建的房间对象加入Global类的Room属性中
        Global.player = Global.Room._player; // 将当前用户对象加入Global类的player属性中
});
```

#### DismissRoom

| Method |
| --- |
| public Client DismissRoom(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 解散房间，仅房主可操作。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| Client | 返回Client对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| OWNER_NOT_MATCH_ROOM | 101109 | 当前玩家非房主，无权限解散房间。 |

Sample Code

```
Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
client.DismissRoom(res =>
{
	if (res.RtnCode == 0)
	{
		// 解散房间成功
	}
	else
	{
		// 解散房间失败
	}
});
```

#### JoinRoom

| Method |
| --- |
| public Room JoinRoom([JoinRoomConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-joinroomconfig-csharp-0000002361516128) joinRoomConfig, [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-csharp-0000002361516136) playerConfig, Action<[JoinRoomBaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-joinroombaseresponse-csharp-0000002361516172)> callback) 根据房间身份标识（房间ID或者房间短码）加入房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| joinRoomConfig | 加入房间基本信息（房间ID或房间短码）。 |
| playerConfig | 选填，玩家信息参数。 |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| [Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-csharp-0000002395196057) | 返回Room对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| JOIN_OR_CREATE_ROOM_FAILED | 91001 | 网络异常，请稍后重试。 |
| PLAYER_ALREADY_IN_ANOTHER_ROOM | 101106 | 玩家已在其他房间中。 |
| PLAYERS_EXCEED_ROOM_MAX | 101107 | 房间中玩家数超上限。 |
| INVALID_JOIN_ROOM | 101117 | 加入的房间无效，房间不存在，请检查房间ID是否准确。 |
| INVALID_ROOM_STATUS | 101120 | 房间在游戏状态，不允许加入，请稍后重试。 |
| ROOM_IS_LOCK | 101142 | 房间已被锁定。 |

Sample Code

```
JoinRoomConfig joinRoomReq = new JoinRoomConfig()
{
	RoomId = "xxx"// 通过房间ID加入房间
};
PlayerConfig playerInfo = new PlayerConfig()
{
	CustomPlayerStatus = 0,
	CustomPlayerProperties = "xxx"
};
Room room = Global.client.JoinRoom(joinRoomReq, playerInfo, JoinRoomCallback); 
Global.Room = room; // 将JoinRoom返回的房间对象加入Global类的Room属性中

public void JoinRoomCallback(JoinRoomBaseResponse res)
{
        // 加入房间中
}
```

#### GetAvailableRooms

| Method |
| --- |
| public void GetAvailableRooms([GetAvailableRoomsConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-getavailableroomsconfig-csharp-0000002395196073) getAvailableRoomsConfig, Action<[GetAvailableRoomsBaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-getavailableroomsbaseresponse-csharp-0000002395196109)> callback) 获取可加入房间列表。 |

**Parameters**

| Name | Description |
| --- | --- |
| getAvailableRoomsConfig | 可加入房间列表的参数。 |
| callback | 回调函数。 |

Sample Code

```
GetAvailableRoomsConfig getRoomReq = new GetAvailableRoomsConfig()
{
	RoomType = "xxx", // 房间类型
	Limit = xxx, // 偏移量
        Sync = true // 是否返回帧同步中的房间
};
Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
client.GetAvailableRooms(getRoomReq, res => {
	if (res.RtnCode == 0)
	{
		// 获取房间列表成功
	}
	else
	{
		// 获取房间列表失败
	}
});
```

#### MatchRoom

| Method |
| --- |
| public void MatchRoom([MatchRoomConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchroomconfig-csharp-0000002395355985) matchRoomConfig, [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-csharp-0000002361516136) playerConfig, Action<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-csharp-0000002395356009)> callback) 进行房间匹配。 |

**Parameters**

| Name | Description |
| --- | --- |
| matchRoomConfig | 房间匹配参数。 |
| playerConfig | 选填，玩家信息参数。 |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| ROOM_MATCH_FAILED | 104101 | 玩家匹配房间失败，请重新发起匹配。如仍然匹配失败，请检查玩家是否已加入其他房间。 |
| ROOM_MATCH_TIMEOUT | 104103 | 玩家匹配超时，请稍后重试。如仍未解决，请联系华为技术支持。 |

Sample Code

```
Dictionary<string, string> matchParams = new Dictionary<string, string>(); // 自定义匹配参数，最多支持5条
matchParams.Add("matchRule1", "xx");
matchParams.Add("matchRule2", "xxx");

MatchRoomConfig matchRoomConfig = new MatchRoomConfig
{
	MatchParams = matchParams,
	RoomType = "xxx", // 房间类型，比如“高手区”、“菜鸟区”
	CustomRoomProperties = "xxx",
	MaxPlayers = 2,
};

PlayerConfig playerConfig = new PlayerConfig
{
	CustomPlayerStatus = 0,
	CustomPlayerProperties = "xxx",
};

Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
client.MatchRoom(matchRoomConfig, playerConfig, response =>
{
	if (response.RtnCode == 0)
	{
		// 房间匹配成功
	}
	else
	{
		// 房间匹配失败
	}
});
```

#### LeaveRoom

| Method |
| --- |
| public Client LeaveRoom(Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 离开房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| Client | 返回Client对象实例。 |

Sample Code

```
Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
client.LeaveRoom(res =>
{
	if (res.RtnCode == 0)
	{
		// 离开房间成功
	}
	else
	{
		// 离开房间失败
	}
});
```

#### CreateGroup

| Method |
| --- |
| public Group CreateGroup([CreateGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-creategroupconfig-csharp-0000002395355977) createGroupConfig, Action<[CreateGroupBaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-creategroupbaseresponse-csharp-0000002361676052)> callback) 创建队伍。创建成功也意味着加入了该队伍。 |

**Parameters**

| Name | Description |
| --- | --- |
| createGroupConfig | 创建队伍信息参数。 |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| [Group](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-csharp-0000002361676004) | 返回Group对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| MAX_PLAYERS_TOO_LARGE_OR_NEGATIVE | 101113 | 最大玩家数超过限制或者为负数，请检查maxPlayers参数设置是否准确。 |

Sample Code

```
CreateGroupConfig createGroupConfig = new CreateGroupConfig
       {
           MaxPlayers = 2,
           GroupName = "",
           IsLock = 0,
           IsPersistent = 0,
           CustomPlayerStatus = "0",
           CustomPlayerProperties = Global.playerName,
           CustomGroupProperties = ""
       };
try
       {
           Global.group = Global.client.CreateGroup(createGroupConfig, CreateGroupCallback);
       }
       catch (SDKException e)
       {
          // 创建小队失败
       }

public void CreateGroupCallback(CreateGroupBaseResponse res)
   {
       if (res.RtnCode == 0)
       {
          // 创建小队成功
       }
       else
       {
           // 创建小队失败
       }
    }
```

#### JoinGroup

| Method |
| --- |
| public Group JoinGroup([JoinGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-joingroupconfig-csharp-0000002361516132) joinGroupConfig, Action<[CreateGroupBaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-creategroupbaseresponse-csharp-0000002361676052)> callback) 根据队伍ID加入队伍。 |

**Parameters**

| Name | Description |
| --- | --- |
| joinGroupConfig | 加入队伍信息参数。 |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| [Group](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-csharp-0000002361676004) | 返回Group对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| GROUP_NOT_EXIST | 101202 | 队伍不存在。 |
| GROUP_IS_LOCK | 101205 | 队伍匹配中或人为锁定，无法加入队伍，请稍后再试或修改队伍属性IsLock的值。 |
| GROUP_IS_FULL | 101206 | 队伍人数已满，请检查当前队伍人数是否已超过100。 |

Sample Code

```
JoinGroupConfig joinGroupConfig = new JoinGroupConfig()
    {
        GroupId = TeamCode.text,
        CustomPlayerStatus = "0",
        CustomPlayerProperties = Global.playerName
    };
     try {
        Global.client.JoinGroup(joinGroupConfig, response =>
        {
            if (response.RtnCode == 0)
            {
             // 加入小队成功，处理游戏逻辑
            }
            else
            {
             // 加入小队失败                
         }
        });
    } catch(SDKException e) {
        // 加入小队失败    
    }
```

#### LeaveGroup

| Method |
| --- |
| public Client LeaveGroup([LeaveGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-leavegroupconfig-csharp-0000002395196077) leaveGroupConfig, Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 离开队伍。 |

**Parameters**

| Name | Description |
| --- | --- |
| leaveGroupConfig | 离开队伍信息参数。 |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| [Client](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-csharp-0000002361516112) | 返回Client对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| GROUP_IS_LOCK | 101205 | 队伍匹配中或人为锁定，无法离开队伍，请稍后再试或修改队伍属性IsLock的值。 |

Sample Code

```
LeaveGroupConfig dismissGroupConfig = new LeaveGroupConfig{
    GroupId = Global.group.GetGroupId()
};
Global.client.LeaveGroup(dismissGroupConfig, response => {
    if (response.RtnCode == 0) {
            // 离开小队成功，处理游戏逻辑
       } else {
           // 离开小队失败
       }
})
```

#### DismissGroup

| Method |
| --- |
| public Client DismissGroup([DismissGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-dismissgroupconfig-csharp-0000002361676024) dismissGroupConfig, Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 解散队伍。 |

**Parameters**

| Name | Description |
| --- | --- |
| dismissGroupConfig | 解散队伍信息参数。 |
| callback | 回调函数。 |

**Return**

| Type | Description |
| --- | --- |
| [Client](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-csharp-0000002361516112) | 返回Client对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| OWNER_NOT_MATCH_GROUP | 101204 | 非队长玩家无权限解散队伍，请检查玩家权限。 |
| GROUP_IS_LOCK | 101205 | 队伍匹配中或人为锁定，无法解散队伍，请稍后再试或修改队伍属性IsLock的值。 |

Sample Code

```
DismissGroupConfig dismissGroupConfig = new DismissGroupConfig {
         GroupId = Global.group.GetGroupId()
};
Global.client.DismissGroup(dismissGroupConfig, response => {
    if (response.RtnCode == 0) {
       // 解散小队成功，处理游戏逻辑
    }
    else {
      // 解散小队失败            
    }
});
```

#### MatchGroup

| Method |
| --- |
| public void MatchGroup([MatchGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchgroupconfig-csharp-0000002361516140) matchGroupConfig, [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-csharp-0000002361516136) playerConfig, Action<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-csharp-0000002395356009)> callback) 组队匹配。 说明： 轮询组队匹配接口时间间隔为2s。 |

**Parameters**

| Name | Description |
| --- | --- |
| matchGroupConfig | 组队匹配参数。 |
| playerConfig | 玩家信息参数。 |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| SDK_GROUP_MEMBERS_ERR | 90011 | 发起匹配时，玩家数和后端配置的玩家数不一致。 |

Sample Code

```
// 创建匹配信息
MatchPlayerInfoParam matchPlayerInfoParam = new MatchPlayerInfoParam();
matchPlayerInfoParam.PlayerId = xxx;

Dictionary<string, string> matchParams = new Dictionary<string, string>();
matchParams.Add("level", "xxx"); // 匹配参数的属性需要与matchCode所属规则中配置的玩家属性一一对应
matchPlayerInfoParam.MatchParams = matchParams;

MatchPlayerInfoParam[] playerInfos = new MatchPlayerInfoParam[1];
playerInfos[0] = matchPlayerInfoParam;

// 封装 matchGroupConfig
MatchGroupConfig matchGroupConfig = new MatchGroupConfig();
matchGroupConfig.MatchCode = "xxx"; // matchCode为HarmonyOS 开发者中心上已配置的匹配规则对应的Code
matchGroupConfig.PlayerInfos = playerInfos;

// 封装 playerConfig
PlayerConfig playerConfig = new PlayerConfig();
playerConfig.CustomPlayerStatus = xxx;
playerConfig.CustomPlayerProperties = "xxx";

Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
client.MatchGroup(matchGroupConfig, playerConfig, response => {
	Debug.Log("组队匹配中：" + Util.ErrorMessage(response));
        // 开始匹配
});
client.OnMatch = response =>
            {
                if ((int) ErrorCode.PLAYER_MATCH_CANCELED == response.RtnCode) {
                    // 匹配取消
                }
                else if ((int) ErrorCode.COMMON_OK == response.RtnCode || 
                         (int) ErrorCode.PLAYER_MATCH_CANCEL_WHEN_SUCCESS == response.RtnCode) 
                {
                    // 匹配成功
                }
                else
               {
                    // 匹配超时等其他匹配异常
                }
            };
```

#### MatchPlayer

| Method |
| --- |
| public void MatchPlayer([MatchPlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchplayerconfig-csharp-0000002395196085) matchPlayerConfig, [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-csharp-0000002361516136) playerConfig, Action<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-csharp-0000002395356009)> callback) 在线匹配。 说明： 轮询在线匹配接口时间间隔为2s。 |

**Parameters**

| Name | Description |
| --- | --- |
| matchPlayerConfig | 在线匹配参数。 |
| playerConfig | 玩家信息参数。 |
| callback | 回调函数。 |

Sample Code

```
Dictionary<string, string> matchParams = new Dictionary<string, string>(); // 自定义匹配参数，最多支持5条
matchParams.Add("level", "10"); // 匹配参数的属性需要与matchCode所属规则中配置的玩家属性一一对应
matchParams.Add("matchRule", "xxx");

MatchPlayerConfig matchPlayerConfig = new MatchPlayerConfig()
{
	MatchCode = "xxx",
	PlayerInfo = new MatchPlayerInfoParam
	{
		PlayerId = "xxx",
		MatchParams = matchParams
	},
        teamInfo = new MatchTeamInfoParam  // 仅非对称匹配时需要设置teamInfo，用于存放队伍编号值
	{
		MatchParams = {
			teamNumber = "xxx", // 即matchCode所属规则中配置的队伍编号值
		}
	}
};
PlayerConfig playerConfig = new PlayerConfig
{
	CustomPlayerStatus = xxx,
	CustomPlayerProperties = "xxx"
};

Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
client.MatchPlayer(matchPlayerConfig, playerConfig, response =>
{
	if (response.RtnCode == 0)
	{
		// 匹配成功逻辑
	}
	else
	{
		// 匹配失败逻辑
	}
});
client.OnMatch = response =>
            {
                if ((int) ErrorCode.PLAYER_MATCH_CANCELED == response.RtnCode) {
                    // 匹配取消
                }
                else if ((int) ErrorCode.COMMON_OK == response.RtnCode || 
                         (int) ErrorCode.PLAYER_MATCH_CANCEL_WHEN_SUCCESS == response.RtnCode) 
                {
                    // 匹配成功
                }
                else
               {
                    // 匹配超时等其他匹配异常
                }
            };
```

#### CancelMatch

| Method |
| --- |
| public void CancelMatch(Action<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-csharp-0000002395356009)> callback) 取消匹配。 说明： 组队匹配模式中，只有队长可以取消匹配。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| SDK_MATCHING | 90008 | 玩家正在匹配中，请稍后查询匹配结果。 |
| PLAYER_MATCH_CANCEL_NO_PERMISSION | 104204 | 组队匹配时非队长玩家无权限取消匹配，请检查玩家权限。 |
| ONLINE_MATCH_PLAYER_MATCH_CANCEL_WHEN_SUCCESS | 104206 | 玩家取消匹配时已经匹配成功。 |

Sample Code

```
Client client = Global.client; // 从Global类的client属性中获取初始化后的client对象
client.CancelMatch();
```

#### RemovePlayer

| Method |
| --- |
| public void RemovePlayer([RemovePlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-kickplayerconfig-0000002395196081) removePlayerConfig, Action<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-csharp-0000002395196101)> callback) 踢出房间内的玩家，仅房主可操作。 说明： 当房间在帧同步中时，房主无法进行踢人操作。 |

**Parameters**

| Name | Description |
| --- | --- |
| removePlayerConfig | 踢人参数。 |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |
| ROOM_INFO_IS_NOT_EXIST | 101103 | 房间信息不存在，建议重新初始化。 |
| OWNER_NOT_MATCH_ROOM | 101109 | 当前玩家非房主，无权限移除玩家。 |
| REMOVE_SELF | 101121 | 不能移除自己，请传入正确的玩家ID。 |

Sample Code

```
RemoveGroupConfig removeGroupConfig = new RemoveGroupConfig{   
    GroupId = "xxx",    
    PlayerId = "xxx"
};
Global.client.RemovePlayer(removeGroupConfig, response =>{   
    if (response.RtnCode == 0)
    {        
        // 移除队员成功
    }else
    {       
        // 移除队员失败
    }
});
```

#### QueryRecordList

| Method |
| --- |
| public void QueryRecordList(Action<[RecordListResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recordlistresponse-csharp-0000002395196113)> callback, int offset = 0, int limit = 20) 查询所有对战记录的列表信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| callback | 回调函数。 |
| offset | 偏移量，默认值为0。 |
| limit | 单次查询最大条目数，默认值为20。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |

Sample Code

```
Global.client.QueryRecordList(0, 20, response => {
	if (response.RtnCode == (int)ErrorCode.COMMON_OK)
	{
                // 查询成功
              foreach (RecordInfo recordInfo in response.RecordInfos)
              {
                     Debug.Log($"recordInfo Id={recordInfo.Id}");
                     Debug.Log($"recordInfo downloadUrl={recordInfo.DownLoadUrl}");
                     Debug.Log($"recordInfo file sha256={recordInfo.FileSha256}");
              }
	      return;
	}else {
              // 查询失败
        }
});
```

#### QueryRecordInfoById

| Method |
| --- |
| public void QueryRecordInfoById(string id, Action<[RecordInfoResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recordinforesponse-csharp-0000002361676056)> callback) 根据对战记录ID查询对战详情。 |

**Parameters**

| Name | Description |
| --- | --- |
| id | 对战记录ID。 |
| callback | 回调函数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-csharp-0000002395196133#ZH-CN_TOPIC_0000002395196133__p2841654143616)。 |

Sample Code

```
Global.client.QueryRecordInfoById(string recordId, response => {
	if (response.RtnCode == (int)ErrorCode.COMMON_OK)
	{
              // 查询成功
              Debug.Log($"recordInfo downloadUrl={response.DownLoadUrl}");
              Debug.Log($"recordInfo file sha256={response.FileSha256}");
	      return;
	}else {
              // 查询失败
        }
});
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
| SDK_FRAME_ID_RANGE_ERROR | 10003 | 帧ID范围错误，请检查frameId参数有效性。 |

Sample Code

```
Global.client.ResetRoomFrameId(saveToPropertiesInfo.currentRoomFrameId, response =>
{
    if (response.RtnCode!=0)
    {
        // 重置帧ID失败
    }else {
	// 重置帧ID成功
    }
});
```
