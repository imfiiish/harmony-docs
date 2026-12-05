---
title: "ServerEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-serverevent-csharp-0000002361516180
fileName: gameobe-serverevent-csharp-0000002361516180
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 帧数据对象"
updated: "2026-10-26 08:59:40"
---
# ServerEvent

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class ServerEvent 服务端事件。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| EventType | string | 事件类型。 1：匹配开始6：加入小队7：离开小队8：解散小队9：更新小队 |
| EventParam | string | 事件参数，JSON对象格式。 示例： { "roomId":"xxx", "group":{ "groupId":"xxx", "ownerId":"xxx", "players":[ { "playerId":"xxx" } ] } } |
