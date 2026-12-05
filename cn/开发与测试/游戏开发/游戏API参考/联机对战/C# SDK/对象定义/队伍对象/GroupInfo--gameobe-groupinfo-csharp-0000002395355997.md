---
title: "GroupInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-groupinfo-csharp-0000002395355997
fileName: gameobe-groupinfo-csharp-0000002395355997
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 队伍对象"
updated: "2026-10-26 08:59:40"
---
# GroupInfo

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class GroupInfo 小队信息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| GroupId | string | 小队ID。 |
| GroupName | string | 小队名称。 |
| CustomGroupProperties | string | 自定义玩家属性。 |
| OwnerId | string | 队长ID。 |
| MaxPlayers | int | 队伍最大支持人数，取值范围为[1, 100]。 |
| IsLock | int | 是否禁止修改。 |
| IsPersistent | int | 是否持久化。 |
| Players | [PlayerInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerinfo-csharp-0000002395356001)[] | 小队内的玩家信息。 |
