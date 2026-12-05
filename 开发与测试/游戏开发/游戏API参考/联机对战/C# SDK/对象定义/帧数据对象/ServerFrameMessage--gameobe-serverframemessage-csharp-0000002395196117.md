---
title: "ServerFrameMessage"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-serverframemessage-csharp-0000002395196117
fileName: gameobe-serverframemessage-csharp-0000002395196117
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 帧数据对象"
updated: "2026-10-26 08:59:40"
---
# ServerFrameMessage

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class ServerFrameMessage 服务端推送消息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| CurrentRoomFrameId | int | 当前房间的帧数据ID。 |
| FrameInfo | [FrameInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameinfo-csharp-0000002361676064)[] | 帧消息。 |
| Ext | [FrameExtInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-frameextinfo-0000002361675988) | 附加信息。 |
| IsReplay | boolean | 是否为补帧。 true：补帧false：正常帧 |
| Time | long | 该帧到达客户端时间。 |
