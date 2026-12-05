---
title: "RtmMessageNotify"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagenotify-csharp-native-0000002358963752
fileName: rtmmessagenotify-csharp-native-0000002358963752
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（Native） > Model > 实时信令 > 公共"
updated: "2026-10-26 08:59:42"
---
# RtmMessageNotify

| Class Info |
| --- |
| public class RtmMessageNotify : [RtmMessageContent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagecontent-csharp-native-0000002392643769) RTM消息通知。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ServerMsgId | string | 全局发送消息唯一标识。 |
| ClientMsgId | string | 客户端发送消息唯一标识。 |
| Timestamp | long | 消息发送时间戳，即距离1970年1月1日0点的毫秒数。 |
| SenderId | string | 消息来自客户端接口发送时，则senderId为消息发送者的玩家ID。消息来自服务端接口发送时，则senderId为空。 |
| FromOpenApi | bool | 是否来自服务端接口发送。 true：来自服务端接口发送false：来自客户端接口发送 |
| MessageType | int | 消息类型。 1：文本2：二进制 |
| MessageString | string | 文本消息内容。 |
| MessageBytes | byte[] | 二进制消息内容。 |
