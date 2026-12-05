---
title: "RoomInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-roominfo-csharp-0000002395196089
fileName: gameobe-roominfo-csharp-0000002395196089
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 房间对象"
updated: "2026-10-26 08:59:40"
---
# RoomInfo

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class RoomInfo 房间信息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| AppId | string | 游戏的AppId。 |
| RoomId | string | 房间ID。 |
| OwnerId | string | 房主ID。 |
| RoomName | string | 房间名称。 |
| RoomCode | string | 房间短码。 |
| RoomType | string | 房间类型。 |
| RoomStatus | int | 房间状态。 0：空闲1：帧同步中 |
| CustomRoomProperties | string | 自定义房间属性。 |
| Router | [RouterInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-routerinfo-csharp-0000002361676036) | 路由信息。 |
| MaxPlayers | int | 房间最大支持人数，取值范围为[1, 100]。 |
| Players | [PlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerinfo-csharp-0000002395356001)[] | 玩家信息。 |
| IsPrivate | int | 房间是否私有。 0：公开1：私有 |
| IsLock | int | 房间是否锁定，锁定状态的房间允许查询获取，但不允许加入。 0：非锁定1：锁定 |
| CreateTime | long | 创建时间。 |
