---
title: "PublishRtmPeerMessageResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/publishrtmpeermessageresult-csharp-native-0000002392643697
fileName: publishrtmpeermessageresult-csharp-native-0000002392643697
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（Native） > Model > 实时信令 > 发布与接收RTM消息"
updated: "2026-10-26 08:59:42"
---
# PublishRtmPeerMessageResult

| Class Info |
| --- |
| public class PublishRtmPeerMessageResult : [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-csharp-native-0000002392723637) 发送RTM点对点消息结果。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| PeerId | string | 消息接收者的玩家ID。 |
| ClientMsgId | string | 客户端发送消息唯一标识。 |
| ServerMsgId | string | 全局发送消息唯一标识。 |
| Code | int | 返回码。 |
| Msg | string | 描述信息。 |
