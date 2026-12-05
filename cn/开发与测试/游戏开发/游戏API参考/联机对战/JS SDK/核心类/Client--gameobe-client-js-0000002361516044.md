---
title: "Client"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-js-0000002361516044
fileName: gameobe-client-js-0000002361516044
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 核心类"
updated: "2026-10-26 08:59:36"
---
# Client

| Class Info |
| --- |
| export class Client 联机对战客户端构造类。 |

#### Constructor Summary

| Constructor Name |
| --- |
| [constructor](#section931693334716)(config: [ClientConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-clientconfig-js-0000002395195997)) 创建联机对战SDK客户端。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| appId | string | 应用ID。 |
| roomId | string | 房间ID。 |
| groupId | string | 队伍ID。 |
| openId | string | 玩家ID。取值范围为1~128个字符。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |
| playerId | string | 玩家联机对战账号ID。 说明： 联机对战服务在初始化后，根据玩家ID为用户玩家生成的联机对战账号ID。 |
| lastRoomId | string | 上次断线的房间ID。 说明： 当玩家登录时，lastRoomId由服务端返回，并更新其值。当玩家创建房间、加入房间或匹配房间后，lastRoomId会更新为当前的房间ID。当玩家离开房间或解散房间后，lastRoomId会置空。 |
| lastGroupId | string | 上次断线的队伍ID。 说明： 当玩家登录时，lastGroupId由服务端返回，并更新其值。当玩家创建或加入队伍时，lastGroupId会更新为当前的队伍ID。当玩家离开或解散队伍后，lastGroupId会置空。 |
| room | [Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-js-0000002395195985) \| null | 对应房间实例。 |
| group | [Group](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-js-0000002361675928) \| null | 对应队伍实例。 |
| loginTimestamp | number | 玩家登录时间戳。 |
| [onInitResult](#section1527014524285) | function | 登录结果监听。 |
| [onMatch](#section763981272918) | function | 匹配结果监听。 |
| [onJoinRoomFailed](#section37661716111417) | function | 创建或加入房间失败监听。 |
| [onKickOff](#section1900183817396) | function | 多端登录离线监听。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| Promise<Client> | [init](#section138221670168)() 初始化客户端。 |
| void | [destroy](#section157274915581)() 销毁Client实例。 |
| Promise<[Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-js-0000002395195985)> | [createRoom](#section1155613935519)(createRoomConfig, playerConfig) 创建房间。 |
| Promise<Client> | [dismissRoom](#section13581121510355)() 解散房间。 |
| Promise<[Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-js-0000002395195985)> | [joinRoom](#section13774175719619)(roomIdentity, playerConfig) 根据房间身份标识（房间ID或者房间短码）加入房间。 |
| Promise<[AvailableRoomsInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-availableroomsinfo-js-0000002395355901)> | [getAvailableRooms](#section660183871119)(getAvailableRoomsConfig) 获取可匹配房间列表。 |
| Promise<[Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-js-0000002395195985)> | [matchRoom](#section13662031171719)(matchRoomConfig, playerConfig) 房间匹配。 |
| Promise<Client> | [leaveRoom](#section23571739153810)() 离开房间。 |
| Promise<[Group](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-js-0000002361675928)> | [createGroup](#section3919150142914)(groupConfig, playerConfig) 创建队伍。 |
| Promise<[Group](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-js-0000002361675928)> | [joinGroup](#section1685415211)(groupId, playerConfig) 根据队伍ID加入队伍。 |
| Promise<Client> | [leaveGroup](#section615091416618)() 离开队伍。 |
| Promise<Client> | [dismissGroup](#section616118548720)() 解散队伍。 |
| Promise<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-0000002395196029)> | [matchGroup](#section3470101083815)(matchGroupConfig, playerConfig?) 组队匹配。 |
| Promise<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-0000002395196029)> | [matchPlayer](#section28079912514)(matchPlayerConfig, playerConfig?) 在线匹配。 |
| void | [matchQuery](#section1155919556103)() 匹配状态查询。 |
| Promise<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-0000002395196029)> | [cancelMatch](#section1264255114913)() 取消匹配。 |
| Promise<Client> | [resetRoomFrameId](#section10592324653)(frameId) 重置房间帧同步的起始帧ID。 |
| Promise<[RecordListResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recordlistresponse-0000002395355929)> | [queryRecordList](#section1868240111317)(offset, limit) 查询所有对战记录的列表信息。 |
| Promise<[RecordInfoResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recordinforesponse-0000002361516092)> | [queryRecordById](#section12305713191215)(recordId) 根据对战记录ID查询对战记录详情。 |

#### Constructors

#### constructor

| Constructor |
| --- |
| constructor(config: [ClientConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-clientconfig-js-0000002395195997)) 创建联机对战SDK客户端。 |

**Parameters**

| Name | Description |
| --- | --- |
| config | 创建客户端参数。 |

#### Properties

#### onInitResult

| Method |
| --- |
| onInitResult(callBack: onInitResultCallBack) 初始化结果监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| resultCode | number | 回调参数，具体码值请参见[Return Code](#ZH-CN_TOPIC_0000002361516044__p2514233123417)。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| LOGIN_BUSY | 103001 | 建链请求超过流控值，请重新加入房间。 |
| CONNECTIONS_EXCEED_MAX | 103006 | 超过最大连接数，请联系华为技术支持。 |

Sample Code

```
client.onInitResult((resultCode) => {
  if(resultCode === 0){
     // 初始化成功，做相关游戏逻辑处理
  } else {
     // 初始化失败，重新初始化或联系华为技术支持
  }
});
```

#### onMatch

| Method |
| --- |
| onMatch(callBack: onMatchCallBack) 匹配结果监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| onMatchResponse | [OnMatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-onmatchresponse-0000002361675972) | 回调参数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| PLAYER_MATCH_FAILED | 104201 | 在线匹配失败，请重新发起匹配。 |
| PLAYER_MATCH_TIMEOUT | 104203 | 在线匹配超时，请稍后重试。如问题仍未解决，请联系华为技术支持。 |
| PLAYER_MATCH_CANCELED | 104205 | 匹配已取消。 |
| PLAYER_MATCH_INVALID_TEAM | 104209 | 玩家想要加入的队伍不存在。 |
| PLAYER_NOT_IN_MATCH | 104211 | 查询匹配结果时，玩家已不在匹配中，请重新发起匹配。 |

Sample Code

```
client.onMatch((onMatchResponse) => {
  // 收到匹配结果，做相关游戏逻辑处理
});
```

#### onJoinRoomFailed

| Method |
| --- |
| onJoinRoomFailed(callBack: onJoinRoomFailedCallBack) 创建或加入房间失败监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gobeerror-js-0000002395195989) | 回调参数。 |

Sample Code

```
client.onJoinRoomFailed((error) => {
    // 加入房间失败通知
});
```

#### onKickOff

| Method |
| --- |
| onKickOff() 多端登录离线监听。 |

Sample Code

```
client.onKickOff(() => {
    // 多端登录离线通知
});
```

#### Methods

#### init

| Method |
| --- |
| init(): Promise<Client> 初始化客户端。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<Client> | 返回Client对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| AUTHENTICATION_FAILED | 2 | 初始化请求鉴权失败，请检查Client对象中设置的相关参数是否准确。 appId和clientId的对应关系是否准确。accessToken的有效性。检查联机对战服务是否开通。如果开启了安全加固特性，检查签名信息有效性。 |
| GET_ACCESS_TOKEN_ERR | 95001 | 初始化请求获取Token失败，请检查Client对象中设置的clientId和clientSecret是否正确。 |

Sample Code

```
const client = new window.GOBE.Client({
  appId: '101*****795', // 应用ID
  openId: '258*****049', // 玩家ID，区别不同用户
  clientId:'382*****115', // 客户端ID
  clientSecret: 'C1BD67*****52DD13', // 客户端密钥
  accessToken: '3AC36D*****2B428E', // HarmonyOS 开发者中心接入凭证（推荐）
});
client.init().then((res) => {
  // 已完成初始化请求，具体初始化结果通过onInitResult回调获取
}).catch((err) => {
  // 初始化请求失败，重新初始化或联系华为技术支持
});
```

#### destroy

| Method |
| --- |
| destroy() 销毁Client实例。 说明： 退出应用时调用此方法。 |

#### createRoom

| Method |
| --- |
| createRoom(createRoomConfig: [CreateRoomConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-createroomconfig-js-0000002395196001), playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)): Promise<Room> 创建房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| createRoomConfig | 房间信息参数。 |
| playerConfig | 选填，玩家信息参数。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-js-0000002395195985)> | 返回Room对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| JOIN_OR_CREATE_ROOM_FAILED | 91001 | 网络异常，请稍后重试。 |
| MAX_PLAYERS_TOO_LARGE_OR_NEGATIVE | 101113 | 最大玩家数超过限制或者为负数，请检查maxPlayers参数设置是否准确。 |
| TOO_MANY_MATCHING_PARAMETERS ONLINE_USERS_EXCEED_MAX | 101123 101135 | 自定义匹配参数matchParams包含的匹配规则超过最大长度，请设置合理的matchParams参数。 当前游戏同一时刻在线的玩家超过上限。 |

Sample Code

```
let currentPlayer;
client.createRoom(
  {
    maxPlayers: 2,
    isPrivate: 0,
    roomName: 'xxxx',
    roomType: 'xxxx', // 房间类型，比如“高手区”、“菜鸟区”
    matchParams: { // 自定义匹配参数，最多支持5条
      param1: 'xxxx',
      param2: 'xxxx',
    }
  },
  {customPlayerStatus: 0, customPlayerProperties: ''}).then((room) => {
    // 创建房间成功
    currentPlayer = room.player;
  }).catch((e) => {
    // 创建房间失败
});
```

#### dismissRoom

| Method |
| --- |
| dismissRoom(): Promise<Client> 解散房间，仅房主可操作。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<Client> | 返回Client对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| OWNER_NOT_MATCH_ROOM | 101109 | 当前玩家非房主，无权限解散房间。 |

Sample Code

```
client.dismissRoom().then((client) => {
  // 解散房间成功
}).catch((e) => {
  // 解散房间失败
});
```

#### joinRoom

| Method |
| --- |
| joinRoom(roomIdentity: string, playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)): Promise<Room> 根据房间身份标识（房间ID或者房间短码）加入房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomIdentity | 房间身份标识（房间ID或房间短码）。 |
| playerConfig | 选填，玩家信息参数。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-js-0000002395195985)> | 返回Room对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| JOIN_OR_CREATE_ROOM_FAILED | 91001 | 网络异常，请稍后重试。 |
| PLAYER_ALREADY_IN_ANOTHER_ROOM | 101106 | 玩家已在其他房间中。 |
| PLAYERS_EXCEED_ROOM_MAX | 101107 | 房间中玩家数超上限。 |
| INVALID_JOIN_ROOM | 101117 | 加入的房间无效，房间不存在，请检查房间ID是否准确。 |
| INVALID_ROOM_STATUS | 101120 | 房间在游戏状态，不允许加入，请稍后重试。 |
| ROOM_IS_LOCK | 101142 | 房间已被锁定。 |

Sample Code

```
// 房间Id或者房间短码
const roomIdentity = 'xxxx';
let currentPlayer;
client.joinRoom(roomIdentity,
  {customPlayerStatus: 0, customPlayerProperties: ''}).then((room) => {
     // 加入房间成功
     currentPlayer = room.player;
  }).catch((e) => {
     // 加入房间失败
  });
```

#### getAvailableRooms

| Method |
| --- |
| getAvailableRooms(getAvailableRoomsConfig: [GetAvailableRoomsConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-getavailableroomsconfig-js-0000002361675944)): Promise<AvailableRoomsInfo> 获取可加入房间列表。 |

**Parameters**

| Name | Description |
| --- | --- |
| getAvailableRoomsConfig | 可加入房间列表的参数。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[AvailableRoomsInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-availableroomsinfo-js-0000002395355901)> | 返回可加入房间列表信息。 |

Sample Code

```
let roomInfos = [];
let getAvailableRoomsConfig = {
   roomType: '蓝队',
   offset: '0',
   limit: 30,
};
client.getAvailableRooms(getAvailableRoomsConfig).then((infos) => {
  // 查询房间列表成功
  roomInfos = infos.rooms;
  // 记录下次查询房间的偏移量
  getAvailableRoomsConfig.offset = infos.offset;
}).catch((e) => {
  // 查询房间列表失败
  roomInfos = [];
});
```

#### matchRoom

| Method |
| --- |
| matchRoom(matchRoomConfig: [MatchRoomConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchroomconfig-js-0000002395196009), playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)): Promise<Room> 进行房间匹配。 |

**Parameters**

| Name | Description |
| --- | --- |
| matchRoomConfig | 房间匹配参数。 |
| playerConfig | 选填，玩家信息参数。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[Room](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-room-js-0000002395195985)> | 返回Room对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| ROOM_MATCH_FAILED | 104101 | 玩家匹配房间失败，请重新发起匹配。如仍然匹配失败，请检查玩家是否已加入其他房间。 |
| ROOM_MATCH_TIMEOUT | 104103 | 玩家匹配超时，请稍后重试。如仍未解决，请联系华为技术支持。 |

Sample Code

```
let currentPlayer;
client.matchRoom({
  matchParams: { // 自定义匹配参数，最多支持5条
    param1: 'xxxx',
    param2: 'xxxx',
  },
  roomType: 'xxxx', // 房间类型，比如“高手区”、“菜鸟区”
  customRoomProperties: 'xxxx',
  maxPlayers: 2,
},{customPlayerStatus: 0, customPlayerProperties: ''}).then((room) => {
  // 房间匹配成功
  currentPlayer = room.player;
}).catch((e) => {
  // 房间匹配失败
});
```

#### leaveRoom

| Method |
| --- |
| leaveRoom(): Promise<Client> 离开房间。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<Client> | 返回Client对象实例。 |

Sample Code

```
client.leaveRoom().then((client) => {
  // 离开房间成功
}).catch((e) => {
  // 离开房间失败
});
```

#### createGroup

| Method |
| --- |
| createGroup(groupConfig: [CreateGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-creategroupconfig-js-0000002395196005), playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)): Promise<Group> 创建队伍。创建成功也意味着加入了该队伍。 |

**Parameters**

| Name | Description |
| --- | --- |
| groupConfig | 创建队伍信息参数。 |
| playerConfig | 玩家信息参数。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[Group](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-js-0000002361675928)> | 返回Group对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| MAX_PLAYERS_TOO_LARGE_OR_NEGATIVE | 101113 | 最大玩家数超过限制或者为负数，请检查maxPlayers参数设置是否准确。 |

Sample Code

```
let group;
// 创建队伍方法参数
const createGroupConfig = {
  maxPlayers: 2,
  groupName: '蓝队',
  customGroupProperties: 'xxx',
  isLock: 0,
  isPersistent: 0,
};
// 玩家自定义参数
const playerConfig = {
  customPlayerStatus: 0,
  customPlayerProperties: 'xxx',
}
client.createGroup(createGroupConfig, playerConfig)
.then((groupInfo) => {
  // 创建队伍成功，并更新队伍信息
  group = groupInfo;
}).catch((e) => {
  // 创建队伍失败
});
```

#### joinGroup

| Method |
| --- |
| joinGroup(groupId: string, playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)): Promise<Group> 根据队伍ID加入队伍。 |

**Parameters**

| Name | Description |
| --- | --- |
| groupId | 队伍ID。 |
| playerConfig | 玩家信息参数。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[Group](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-js-0000002361675928)> | 返回Group对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| GROUP_NOT_EXIST | 101202 | 队伍不存在。 |
| GROUP_IS_LOCK | 101205 | 队伍匹配中或人为锁定，无法加入队伍，请稍后再试或修改队伍属性isLock的值。 |
| GROUP_IS_FULL | 101206 | 队伍人数已满，请检查当前队伍人数是否已超过100。 |

Sample Code

```
// 队伍ID
const groupId = 'xxxxxx';
// 玩家自定义参数
const playerConfig = {
  customPlayerStatus: 0,
  customPlayerProperties: 'xxx',
}
client.joinGroup(groupId, playerConfig)
.then((groupInfo) => {
  // 加入队伍成功，并更新队伍信息
  group = groupInfo;
}).catch((e) => {
  // 加入队伍失败
});
```

#### leaveGroup

| Method |
| --- |
| leaveGroup(): Promise<Client> 离开队伍。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[Client](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-js-0000002361516044)> | 返回Client对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| GROUP_IS_LOCK | 101205 | 队伍匹配中或人为锁定，无法离开队伍，请稍后再试或修改队伍属性isLock的值。 |

Sample Code

```
client.leaveGroup().then(() => {
  // 退出队伍中...
}).catch((e) => {
  // 退出队伍失败
});
```

#### dismissGroup

| Method |
| --- |
| dismissGroup(): Promise<Client> 解散队伍。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[Client](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-js-0000002361516044)> | 返回Client对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| OWNER_NOT_MATCH_GROUP | 101204 | 非队长玩家无权限解散队伍，请检查玩家权限。 |
| GROUP_IS_LOCK | 101205 | 队伍匹配中或人为锁定，无法解散队伍，请稍后再试或修改队伍属性isLock的值。 |

Sample Code

```
client.dismissGroup().then(() => {
  // 队伍解散中...
}).catch((e) => {
  // 解散队伍失败
});
```

#### matchGroup

| Method |
| --- |
| matchGroup(matchGroupConfig: [MatchGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchgroupconfig-js-0000002361675952), playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)): Promise<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-0000002395196029)> 组队匹配。 说明： 队长才能主动发起组队匹配，队员通过广播通知被动调起组队匹配。轮询组队匹配接口时间间隔为2s。 |

**Parameters**

| Name | Description |
| --- | --- |
| matchGroupConfig | 组队匹配参数。 |
| playerConfig | 玩家信息参数。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-0000002395196029)> | 返回匹配响应信息。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| SDK_GROUP_MEMBERS_ERR | 90011 | 发起匹配时，玩家数和后端配置的玩家数不一致。 |

Sample Code

```
// 组队匹配参数
const matchGroupConfig = {
  playerInfos: [
    {
      playerId: "xxxxxx",
      matchParams: {
        param1: 'xxx', // 匹配参数的属性需要与matchCode所属规则中配置的玩家属性一一对应
        param2: 'xxx', // 例如 'level': 10
      },
    },
  ],
  teamInfo: { // 仅非对称匹配时需要设置teamInfo，用于存放队伍编号值
    matchParams: {
      teamNumber: 'xxx', // 即matchCode所属规则中配置的队伍编号值
    },
  },
  matchCode: "xxxxxx",
};
// 玩家自定义参数
const playerConfig = {
  customPlayerStatus: 0,
  customPlayerProperties: "xxx",
};
client.matchGroup(matchGroupConfig, playerConfig);
```

#### matchPlayer

| Method |
| --- |
| matchPlayer(matchPlayerConfig: [MatchPlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchplayerconfig-js-0000002395355909), playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)): Promise<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-0000002395196029)> 在线匹配。 说明： 轮询在线匹配接口时间间隔为2s。 |

**Parameters**

| Name | Description |
| --- | --- |
| matchPlayerConfig | 在线匹配参数。 |
| playerConfig | 玩家信息参数。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-0000002395196029)> | 返回匹配响应信息。 |

Sample Code

```
// 在线匹配参数
const matchPlayerConfig = {
  playerInfo: {
    playerId: 'xxxxxx',
    matchParams: {
      param1: 'xxx', // 匹配参数的属性需要与matchCode所属规则中配置的玩家属性一一对应
      param2: 'xxx', // 例如 'level': 10
    },
  },
  teamInfo: { // 仅非对称匹配时需要设置teamInfo，用于存放队伍编号值
    matchParams: {
       teamNumber: 'xxx', // 即matchCode所属规则中配置的队伍编号值
    }
  },
  matchCode: 'xxxxxx',
};
// 玩家自定义参数
const playerConfig = {
  customPlayerStatus: 0,
  customPlayerProperties: 'xxx',
}
client.matchPlayer(matchPlayerConfig, playerConfig);
```

#### matchQuery

| Method |
| --- |
| matchQuery(playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)) 匹配状态查询。 |

**Parameters**

| Name | Description |
| --- | --- |
| playerConfig | 玩家信息参数，选填。 |

Sample Code

```
// 匹配开始监听
global.group.onMatchStart((res) => {
  let parseRes = JSON.parse(res.eventParam);
  // 匹配开始，队伍成员发起组队匹配
  if (parseRes?.group?.ownerId != global.client.playerId) {
     global.client.matchQuery();
  }
});
```

#### cancelMatch

| Method |
| --- |
| cancelMatch(): Promise<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-0000002395196029)> 取消匹配。 说明： 组队匹配模式中，只有队长可以取消匹配。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[MatchResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchresponse-0000002395196029)> | 返回匹配响应信息。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| SDK_MATCHING | 90008 | 玩家正在匹配中，请稍后查询匹配结果。 |
| PLAYER_MATCH_CANCEL_NO_PERMISSION | 104204 | 组队匹配时非队长玩家无权限取消匹配，请检查玩家权限。 |
| ONLINE_MATCH_PLAYER_MATCH_CANCEL_WHEN_SUCCESS | 104206 | 玩家取消匹配时已经匹配成功。 |

Sample Code

```
client.cancelMatch().then(res => {
    // 匹配取消成功
}).catch(err => {
    // 匹配取消失败
});
```

#### queryRecordList

| Method |
| --- |
| queryRecordList(offset: number, limit: number) 查询所有对战记录的列表信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| offset | 偏移量，默认值为0。 |
| limit | 单次查询最大条目数，默认值为20。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[RecordListResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recordlistresponse-0000002395355929)> | 对战记录列表信息。 |

Sample Code

```
client.queryRecordList(offset = 0, limit = 20).then((res: RecordListResponse) => {
   // 查询成功
   if(res.length > 0){
       // 处理对战回放数据
   }
}).catch((err) => {
   // 查询失败
});
```

#### queryRecordById

| Method |
| --- |
| queryRecordById(recordId: string) 根据对战记录ID查询对战记录详情。 |

**Parameters**

| Name | Description |
| --- | --- |
| recordId | 对战记录ID。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[RecordInfoResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-recordinforesponse-0000002361516092)> | 对战记录详情。 |

Sample Code

```
client.queryRecordById(recordId: string).then((res: RecordInfoResponse) => {
    // 查询成功
    if(res.url) {
        // 根据res.url下载对应的record文件，将成功下载的文件生成sha256与res.fileSha256值对比，校验文件完整性
        // 解析下载的record文件数据做游戏回放处理
    }
}).catch((err) => {
    // 查询失败
});
```

#### resetRoomFrameId

| Method |
| --- |
| resetRoomFrameId(frameId: number): Promise<Client> 重置房间帧同步的起始帧ID。 说明： 在游戏中，应用异常退出（如后台进程被杀等），重新登录并加入房间成功时调用此方法。 |

**Parameters**

| Name | Description |
| --- | --- |
| frameId | 起始帧ID。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<Client> | 返回Client对象实例。 |

Sample Code

```
client.resetRoomFrameId(0);
```
