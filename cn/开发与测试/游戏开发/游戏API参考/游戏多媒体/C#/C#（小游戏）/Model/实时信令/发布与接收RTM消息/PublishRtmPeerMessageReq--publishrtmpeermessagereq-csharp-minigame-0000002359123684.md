---
title: "PublishRtmPeerMessageReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmpeermessagereq-csharp-minigame-0000002359123684
fileName: publishrtmpeermessagereq-csharp-minigame-0000002359123684
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（小游戏） > Model > 实时信令 > 发布与接收RTM消息"
updated: "2026-10-26 08:59:42"
---
# PublishRtmPeerMessageReq

| Class Info |
| --- |
| public class PublishRtmPeerMessageReq : [RtmMessageContent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagecontent-csharp-minigame-0000002392723705) 发送RTM点对点消息请求。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| PeerId | string | 消息接收者的玩家ID。 |
| MessageType | int | 消息类型。 1：文本2：二进制 |
| MessageString | string | 文本消息内容。 |
| MessageBytes | byte[] | 二进制消息内容。 |
