---
title: "SendToClientInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-sendtoclientinfo-csharp-0000002361516148
fileName: gameobe-sendtoclientinfo-csharp-0000002361516148
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 房间对象"
updated: "2026-10-26 08:59:41"
---
# SendToClientInfo

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class SendToClientInfo 发送房间内消息参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| Type | int | Mandatory | 消息接收者类型。 0：发送给房间内全部玩家1：发送给房间内除本人外的其他所有玩家2：发送给recvPlayerIdList的玩家 |
| Msg | string | Mandatory | 消息内容，最大支持512个字符。 |
| RecvPlayerIdList | List<string> | Optional | 接收消息的玩家ID列表。 |
