---
title: "MatchRoomConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchroomconfig-csharp-0000002395355985
fileName: gameobe-matchroomconfig-csharp-0000002395355985
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 客户端对象 > 匹配配置"
updated: "2026-10-26 08:59:41"
---
# MatchRoomConfig

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class MatchRoomConfig 房间匹配参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| MatchParams | Dictionary<string, string> | Optional | 自定义匹配参数，JSON结构，最多支持5条匹配规则。 |
| MaxPlayers | int | Mandatory | 最大玩家数，取值范围为[1, 100]。 说明： 用于匹配不到房间时创建房间。 |
| RoomType | string | Optional | 房间类型。 说明： 用于匹配不到房间时创建房间。 |
| CustomRoomProperties | string | Optional | 自定义房间属性。 说明： 用于匹配不到房间时创建房间。 |
