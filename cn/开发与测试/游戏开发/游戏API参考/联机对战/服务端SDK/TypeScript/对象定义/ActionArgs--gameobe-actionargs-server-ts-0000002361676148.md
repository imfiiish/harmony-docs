---
title: "ActionArgs"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148
fileName: gameobe-actionargs-server-ts-0000002361676148
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > 服务端SDK > TypeScript > 对象定义"
updated: "2026-10-26 08:59:40"
---
# ActionArgs

| Interface Info |
| --- |
| export interface ActionArgs 回调参数。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| sender | string | 触发回调接口的玩家ID。 |
| gameData | string | 客户端发送给实时服务器的游戏数据。 |
| roomId | string | 房间ID。 |
| SDK | object | 包含实时服务器SDK提供的一些方法，具体请参见[Methods](#section648724914565)。 SDK: { requestFrame: (beginFrameId: number, size: number) => Promise<void>; sendData: (data: string) => Promise<void>; setCache: (key: string, value: string, expireTime: number) => Promise<void>; setCacheIfNotExist: (key: string, value: string, expireTime: number) => Promise<void>; getCache: (key: string) => Promise<CacheValue>; deleteCache: (key: string) => Promise<void>; getRoomInfo: () => Promise<RoomInfo>; updateRoomProperties: (updateRoomInfo: UpdateRoomInfo) => Promise<void>; removePlayer: (playerId: string) => Promise<void>; dismiss:() => Promise<void>; getAutoFrame: () => boolean; getFrameRate: () => number; log: { info: (message: string) => void; warn: (message: string) => void; error: (message: string) => void; }; }; |

#### Methods

#### requestFrame

| Method |
| --- |
| requestFrame(beginFrameId: number, size: number): Promise<void> 请求补帧。 |

**Parameters**

| Name | Description |
| --- | --- |
| beginFrameId | 起始帧ID。 |
| size | 请求帧数。 |

**Sample Code**

```
let beginFrameId = xxx;
let requestFrameSize = xxx;
args.SDK.requestFrame(beginFrameId, requestFrameSize).then(() => {
// 请求补帧相关逻辑
}).catch(err => {
});
```

#### sendData

| Method |
| --- |
| sendData(data: string): Promise<void> 实时服务器向房间内所有玩家广播消息。 |

**Parameters**

| Name | Description |
| --- | --- |
| data | 消息内容。 |

**Sample Code**

```
const gameData = 'xxx';
args.SDK.sendData(gameData).then( ()=> {
    // 发送游戏数据成功
}).catch( err => {
    // 发送游戏数据失败
});
```

#### setCache

| Method |
| --- |
| setCache(key: string, value: string, expireTime: number): Promise<void> 用于实时服务器设置缓存信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| key | 缓存信息键值对中的键。 |
| value | 缓存信息键值对中的值。 |
| expireTime | 缓存过期时间，单位：秒，最长可设置为1天。 |

**Sample Code**

```
args.SDK.setCache('roomOwner', 'playerId', 86400).then(()=> {
    // 设置缓存成功
}).catch( err => {
    // 设置缓存失败
});
```

#### setCacheIfNotExist

| Method |
| --- |
| setCacheIfNotExist: (key: string, value: string, expireTime: number) => Promise<void> 用于实时服务器设置缓存信息。 说明： 只有当所设置的键不存在才会设置缓存信息，否则会抛出异常，返回错误信息“set fail, key is already existed”。 |

**Parameters**

| Name | Description |
| --- | --- |
| key | 缓存信息键值对中的键。 |
| value | 缓存信息键值对中的值。 |
| expireTime | 缓存过期时间，单位：秒，最长可设置为1天。 |

**Sample Code**

```
args.SDK.setCacheIfNotExist('roomOwner', 'playerId', 86400).then(() => {
    args.SDK.log.info('setCacheIfNotExist success');
}).catch(err => {
    args.SDK.log.error('setCacheIfNotExist fail: ' + err);
});
```

#### getCache

| Method |
| --- |
| getCache(key: string): Promise<CacheValue> 实时服务器获取已缓存的信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| key | 缓存信息键值对中的键。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[CacheValue](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-cachevalue-server-ts-0000002361676156)> | 缓存消息。 |

**Sample Code**

```
args.SDK.getCache('example').then( value => {
    // 获取缓存成功
}).catch( err => {
    // 获取缓存失败
});
```

#### deleteCache

| Method |
| --- |
| deleteCache(key: string): Promise<void> 删除缓存信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| key | 缓存信息键值对中的键。 |

**Sample Code**

```
args.SDK.deleteCache('example').then( () => {
    // 删除缓存成功
}).catch( err => {
    // 删除缓存失败
});
```

#### getRoomInfo

| Method |
| --- |
| getRoomInfo(): Promise<RoomInfo> 获取房间信息。 |

**Return**

| Type | Description |
| --- | --- |
| Promise<[RoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-server-ts-0000002395356105)> | 房间信息。 |

**Sample Code**

```
args.SDK.getRoomInfo().then( roomInfo => {
    // 获取房间信息成功
}).catch( err => {
    // 获取房间信息失败
});
```

#### updateRoomProperties

| Method |
| --- |
| updateRoomProperties(updateRoomInfo: [UpdateRoomInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updateroominfo-server-ts-0000002395196209)): Promise<void> 修改房间属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| updateRoomInfo | 房间属性。 |

**Sample Code**

```
let roomProperties = {
    customRoomProperties: "newRoomProperties",
    isPrivate: 0,
    ownerId: "xxx",
}
// 只修改customRoomProperties、isPrivate和ownerId属性
args.SDK.updateRoomProperties(roomProperties).then(() => {
    args.SDK.log.info('updateRoomProperties success');
}).catch(err => {
    args.SDK.log.error('updateRoomProperties fail ' + err);
})
```

#### removePlayer

| Method |
| --- |
| removePlayer(playerId: string): Promise<void> 移除房间内玩家。 |

**Parameters**

| Name | Description |
| --- | --- |
| playerId | 玩家ID。 |

**Sample Code**

```
args.SDK.removePlayer('123456').then(() => {
    args.SDK.log.info('removePlayer success');
}).catch(err => {
    args.SDK.log.error('removePlayer fail ' + err);
})
```

#### dismiss

| Method |
| --- |
| dismiss(): Promise<void> 解散房间。 |

**Sample Code**

```
args.SDK.dismiss().then(() => {
    args.SDK.log.info('dismiss success');
}).catch(err => {
    args.SDK.log.error('dismiss fail ' + err);
})
```

#### getAutoFrame

| Method |
| --- |
| getAutoFrame(): boolean 查询是否自动补帧。 |

**Return**

| Type | Description |
| --- | --- |
| boolean | 是否自动补帧。 true：自动补帧false：非自动补帧。 |

**Sample Code**

```
if (args.SDK.getAutoFrame()) {
// 自动补帧相关逻辑处理
} else {
// 非自动补帧相关逻辑处理
}
```

#### getFrameRate

| Method |
| --- |
| getFrameRate(): number 获取帧率。 |

**Return**

| Type | Description |
| --- | --- |
| number | 帧率。 |

**Sample Code**

```
let frameRate = args.SDK.getFrameRate();
```

#### log

| Method |
| --- |
| info(message: string) => void 打印info日志信息。 |
| warn(message: string) => void 打印warn日志信息。 |
| error(message: string) => void 打印error日志信息。 |

**Parameters**

| Name | Description |
| --- | --- |
| message | 需打印的日志信息。 |

**Sample Code**

```
args.SDK.log.info("this is an info log.");
args.SDK.log.warn("this is a warning log.");
args.SDK.log.error("this is an error log.");
```
