---
title: "RtmChannelHistoryMessageNotify"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelhistorymessage-csharp-native-0000002359123648
fileName: rtmchannelhistorymessage-csharp-native-0000002359123648
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（Native） > Model > 实时信令 > 查询频道历史消息"
updated: "2026-10-26 08:59:42"
---
# RtmChannelHistoryMessageNotify

| Class Info |
| --- |
| public class RtmChannelHistoryMessageNotify : [ReceiveRtmChannelMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/receivertmchannelmessagenotify-csharp-native-0000002392643701) RTM频道历史消息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChannelId | string | 频道ID。 |
| ServerMsgId | string | 全局发送消息唯一标识。 |
| ClientMsgId | string | 客户端发送消息唯一标识。 |
| Timestamp | long | 消息发送时间戳，即距离1970年1月1日0点的毫秒数。 |
| SenderId | string | 消息来自客户端接口发送时，则senderId为消息发送者的玩家ID。消息来自服务端接口发送时，则senderId为空。 |
| FromOpenApi | bool | 是否来自服务端接口发送。 true：来自服务端接口发送false：来自客户端接口发送 |
| MessageType | int | 消息类型。 1：文本2：二进制 |
| MessageString | string | 文本消息内容。 |
| MessageBytes | byte[] | 二进制消息内容。 |
