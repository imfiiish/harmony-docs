---
title: "Group"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-group-js-0000002361675928
fileName: gameobe-group-js-0000002361675928
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 核心类"
updated: "2026-10-26 08:59:38"
---
# Group

| Class Info |
| --- |
| export class Group 联机对战队伍管理类。 |

#### Constructor Summary

| Constructor Name |
| --- |
| [constructor](#section931693334716)(client: [Client](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-js-0000002361516044), config: [GroupInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-groupinfo-js-0000002395196021)) 构造Group类的新实例。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| appId | string | 应用ID。 |
| roomId | string | 房间ID。 |
| groupId | string | 队伍ID。 |
| openId | string | 玩家ID，取值范围为1~128个字符。 说明： 可以是您的游戏在第三方平台生成的玩家ID ，或者是您的自建账号体系生成的玩家ID。 |
| playerId | string | 玩家联机对战账号ID。 说明： 联机对战服务在初始化后，根据玩家ID为用户玩家生成的联机对战账号ID。 |
| lastRoomId | string | 上次断线的房间ID。 |
| groupName | string | 队伍名称。 |
| maxPlayers | string | 队伍最大支持人数，取值范围为[1, 100]。 |
| ownerId | string | 队长ID。 |
| customGroupProperties | string | 自定义队伍属性。 |
| isLock | number | 队伍是否禁止加入。 0：不禁止1：禁止 默认值为0。 |
| isPersistent | number | 是否持久化。 0：不持久化1：持久化 默认值为0。 |
| players | [PlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerinfo-js-0000002361516084)[] | 房间玩家列表。 |
| player | [Player](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-player-js-0000002395355889) | 玩家自己。 |
| [onMatchStart](#section19313911106) | function | 组队开始匹配监听。 |
| [onJoin](#section18147174541018) | function | 加入队伍监听。 |
| [onLeave](#section1171205017107) | function | 离开队伍监听。 |
| [onDismiss](#section107791654151014) | function | 解散队伍监听。 |
| [onUpdate](#section14195409115) | function | 更新队伍信息监听。 |
| [onDisconnect](#section388281874) | function | websocket异常断开连接监听。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| void | [removeAllListeners](#section163041724173911)() 移除所有事件监听。 |
| Promise<Group> | [query](#section13774175719619)() 队伍信息查询。 |
| Promise<void> | [removePlayer](#section282033713131)(playerId: string) 移除队伍内玩家。 |
| Promise<void> | [leave](#section121060521506)() 离开队伍。 |
| Promise<void> | [dismiss](#section464518406420)() 解散队伍。 |
| Promise<void> | [updateGroup](#section149471253318)(config: [UpdateGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updategroupconfig-js-0000002361675964)) 更新队伍信息。 |
| Promise<void> | [reconnect](#section7567415154414)(playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)) 重连小队。 |

#### Constructors

#### constructor

| Constructor |
| --- |
| constructor(client: [Client](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-client-js-0000002361516044), config: [GroupInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-groupinfo-js-0000002395196021)) 构造Group类的新实例。 |

**Parameters**

| Name | Description |
| --- | --- |
| client | 联机对战客户端构造类。 |
| config | 队伍信息。 |

#### Properties

#### onMatchStart

| Property |
| --- |
| onMatchStart() 组队开始匹配监听。 |

Sample Code

```
group.onMatchStart(() => {
  // 队长发起组队匹配
  if(group.ownerId !== group.player.playerId){
    // 小队非队长成员发起组队匹配
    client.matchGroup();
    ...
  }
});
```

#### onJoin

| Property |
| --- |
| onJoin(callBack: onJoinCallBack) 加入队伍监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| playerInfo | [PlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerinfo-js-0000002361516084) | 回调参数。 |

Sample Code

```
group.onJoin((playerInfo) => {
  // 玩家加入队伍
});
```

#### onLeave

| Property |
| --- |
| onLeave(callBack: onLeaveCallBack) 离开队伍监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| playerInfo | [PlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerinfo-js-0000002361516084) | 回调参数。 |

Sample Code

```
group.onLeave((playerInfo) => {
  // 玩家离开队伍
});
```

#### onDismiss

| Property |
| --- |
| onDismiss() 解散队伍监听。 |

Sample Code

```
group.onDismiss(() => {
  // 队伍解散成功
});
```

#### onUpdate

| Property |
| --- |
| onUpdate(callBack: onUpdateCallBack) 更新队伍信息监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| groupInfo | [GroupInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-groupinfo-js-0000002395196021) | 回调参数。 |

Sample Code

```
group.onUpdate((groupInfo) => {
  // 更新队伍信息成功
});
```

#### onDisconnect

| Property |
| --- |
| onDisconnect(callBack: onDisconnectCallBack) 异常断开连接监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| player | [FramePlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameplayerinfo-0000002395196037) | 回调参数。 |

Sample Code

```
group.onDisconnect((playerInfo) => {
  // 当前玩家断线
  if(playerInfo.playerId === group.playerId){
     // 重连逻辑
  }
});
```

#### Methods

#### removeAllListeners

| Method |
| --- |
| removeAllListeners() 移除所有事件监听。 |

Sample Code

```
group.removeAllListeners();
```

#### query

| Method |
| --- |
| query(): Promise<Group> 队伍信息查询。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<Group> | 返回Group对象实例。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| PLAYER_NOT_IN_CURRENT_GROUP | 101201 | 玩家不在队伍内。 |
| GROUP_NOT_EXIST | 101202 | 队伍不存在。 |

Sample Code

```
group.query().then((group) => {
  // 队伍信息查询成功，更新group
}).catch((e) => {
  // 队伍信息查询失败
});
```

#### removePlayer

| Method |
| --- |
| removePlayer(playerId: string): Promise<void> 移除队伍内玩家。 说明： 只有队长才有权限移除其他队员，其他队员通过onLeave收到玩家被踢通知。 |

**Parameters**

| Name | Description |
| --- | --- |
| playerId | 被移除出队伍的玩家ID。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| OWNER_NOT_MATCH_GROUP | 101204 | 非队长玩家无权限移除玩家，请检查玩家权限。 |

Sample Code

```
group.removePlayer(playerId).then(() => {
  // 移除玩家成功，更新group
}).catch((e) => {
  // 移除玩家失败
});
```

#### leave

| Method |
| --- |
| leave(): Promise<void> 离开队伍。 |

Sample Code

```
group.leave().then(() => {
  // 离开队伍成功
}).catch((e) => {
  // 离开队伍失败
});
```

#### dismiss

| Method |
| --- |
| dismiss(): Promise<void> 解散队伍，仅队长可操作。 |

Sample Code

```
group.dismiss().then(() => {
  // 解散队伍成功
}).catch((e) => {
  // 离开队伍失败
});
```

#### updateGroup

| Method |
| --- |
| updateGroup(config: [UpdateGroupConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updategroupconfig-js-0000002361675964)): Promise<void> 更新队伍信息，仅队长可操作。 |

**Parameters**

| Name | Description |
| --- | --- |
| config | 更新队伍信息参数。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| PLAYER_NOT_IN_CURRENT_GROUP | 101201 | 玩家不在队伍内。 |
| GROUP_NOT_EXIST | 101202 | 队伍不存在。 |
| OWNER_NOT_MATCH_GROUP | 101204 | 非队长玩家无权限更新队伍信息，请检查玩家权限。 |
| NEW_PLAYER_NOT_IN_GROUP | 101208 | 玩家修改队伍信息时，指定的新队长不在当前队伍。 |

Sample Code

```
group.updateGroup().then(() => {
  // 更新队伍信息中...
}).catch((e) => {
  // 更新队伍信息失败
});
```

#### reconnect

| Method |
| --- |
| reconnect(playerConfig?: [PlayerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerconfig-js-0000002395355905)) 重连小队。 |

**Parameters**

| Name | Description |
| --- | --- |
| playerConfig | 选填，玩家信息配置。 |

**Return Code**

| **Return Code** | Value | Description |
| --- | --- | --- |
| 通用错误码 | - | 具体请参见[返回码](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-errorcode-js-0000002361516108#ZH-CN_TOPIC_0000002361516108__p2841654143616)。 |
| GROUP_IS_LOCK | 101205 | 当前小队被锁定。 |
| GROUP_IS_FULL | 101206 | 小队已达到人数上限。 |
| GROUP_NOT_EXIST | 101202 | 小队不存在。 |

Sample Code

```
group.reconnect().then(() => {
  // 重连成功
}).catch((error) => {
  // 重连失败
});
```
