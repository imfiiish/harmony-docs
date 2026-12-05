---
title: "LocalServerMethodRoute"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-localservermethodroute-server-ts-0000002395356097
fileName: gameobe-localservermethodroute-server-ts-0000002395356097
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > 服务端SDK > TypeScript > 核心接口"
updated: "2026-10-26 08:59:40"
---
# LocalServerMethodRoute

| Interface Info |
| --- |
| export interface LocalServerMethodRoute 联机对战实时服务器本地调试路由接口。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| Promise<[AuthResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-authresponse-server-ts-0000002395196221)> | [init](#section98321185316)(appId: string, clientId: string, clientSecret: string) SDK初始化。 |
| Promise<[AvailableRoomsResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-availableroomsresponse-server-ts-0000002361676168)> | [getRoomList](#section1359195983413)(roomType: string) 获取房间列表。 |
| Promise<[BaseResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-baseresponse-server-ts-0000002361516296)> | [joinRoom](#section979417124212)(roomCode?: string, roomId?: string) 加入房间。 |

#### Methods

#### init

| Method |
| --- |
| init(appId: string, clientId: string, clientSecret: string) 初始化。 |

**Parameters**

| Name | Description |
| --- | --- |
| appId | 必填，应用ID。 说明： 您可登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入“开发者管理 > ID、证书和Profile> APP ID > APP ID列表” 获取“APP ID”信息。 |
| clientId | 必填，客户端ID。 说明： 您可登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理” 获取客户端ID中的“Client ID"信息。 |
| clientSecret | 必填，客户端密钥。 说明： 您可登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入“开发者管理 > ID、证书和Profile> APP ID > 项目管理” 获取客户端ID中的“Client Secret"信息。 |

**Sample Code**

```
GOBERTS.localServerMethodRoute.init(globalAppId, globalClientId, globalClientSecret).then(response => {
    console.log(`Server running at http://${listenIp}:${listenPort}/`);
});
```

#### getRoomList

| Method |
| --- |
| getRoomList(roomType: string) 获取房间列表。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomType | 房间类型。 |

**Sample Code**

```
GOBERTS.localServerMethodRoute.getRoomList(queryObj.roomType ? queryObj.roomType : defaultRoomType).then(response => {
    // 处理获取到房间列表信息response
});
```

#### joinRoom

| Method |
| --- |
| joinRoom(roomCode?: string, roomId?: string) 加入房间。 |

**Parameters**

| Name | Description |
| --- | --- |
| roomCode | 选填，房间6位短码。 |
| roomId | 选填，房间ID。 |

**Sample Code**

```
GOBERTS.localServerMethodRoute.joinRoom(queryObj.roomCode, queryObj.roomId).then(response => {
    if (response.rtnCode == 0) {
       // 加入房间成功
    } else {
       // 加入房间失败
    }
});
```
