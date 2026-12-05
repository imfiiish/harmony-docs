---
title: "VoiceParam"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/minigame-voiceparam-js-0000002392723517
fileName: minigame-voiceparam-js-0000002392723517
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏） > Model > 语音转文本"
updated: "2026-10-26 08:59:40"
---
# VoiceParam

| Interface Info |
| --- |
| export type RtmChannelHistoryMessage = [ReceiveRtmChannelMessageNotify](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-receivertmchannelmessagenotify-minigame-0000002358963616) RTM频道历史信息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| channelId | string | 频道ID。 |
| senderId | string | 消息来自客户端接口时，则senderId为消息发送者的玩家ID。消息来自服务端接口时，则senderId为空。 |
| messageType | number | 消息类型。 1：文本2：二进制 |
| message | string \| Uint8Array | 消息内容。 |
| isFromOpenApi | boolean | 是否来自服务端接口。 true：来自服务端接口false：来自客户端接口 |
| timestamp | number | 消息发送时间戳，即距离1970年1月1日0点的毫秒数。 |
| clientMsgId | string | 客户端发送消息唯一标识。 |
| serverMsgId | string | 全局发送消息唯一标识。 |
