---
title: "UpdateRoomPropertiesConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updateroompropertiesconfig-csharp-0000002395355993
fileName: gameobe-updateroompropertiesconfig-csharp-0000002395355993
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 房间对象"
updated: "2026-10-26 08:59:41"
---
# UpdateRoomPropertiesConfig

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class UpdateRoomPropertiesConfig 更新房间信息参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| CustomRoomProperties | string | Optional | 自定义的房间属性，最大支持2048个字符。 |
| OwnerId | string | Optional | 房主的玩家ID。 |
| IsPrivate | int? | Optional | 房间是否私有。 0：公开1：私有 |
| IsLock | int | Optional | 房间是否锁定，锁定状态的房间允许查询获取，但不允许加入。 0：非锁定1：锁定 |
| RoomName | string | Optional | 房间名称。 |
| RoomType | string | Optional | 自定义的房间类型。 |
