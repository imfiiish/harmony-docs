---
title: "PlayerInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-playerinfo-csharp-0000002395356001
fileName: gameobe-playerinfo-csharp-0000002395356001
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 玩家对象"
updated: "2026-10-26 08:59:40"
---
# PlayerInfo

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class PlayerInfo 玩家信息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| PlayerId | string | 玩家ID。 |
| TeamId | string | 小队ID。 |
| Status | int | 玩家状态。 0：在线3：离线 |
| CustomPlayerStatus | int? | 自定义玩家状态。 |
| CustomPlayerProperties | string | 自定义玩家属性。 |
| IsRobot | number | 只读，是否为机器人。 0：不是1：是 默认值为0。 |
| robotName | string | 只读，机器人名字。 |
| MatchParams | Dictionary<string, string> | 只读，自定义匹配参数，JSON结构。 |
