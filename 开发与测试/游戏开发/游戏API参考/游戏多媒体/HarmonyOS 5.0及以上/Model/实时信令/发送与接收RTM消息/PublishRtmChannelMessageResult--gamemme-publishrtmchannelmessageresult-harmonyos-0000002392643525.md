---
title: "PublishRtmChannelMessageResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmchannelmessageresult-harmonyos-0000002392643525
fileName: gamemme-publishrtmchannelmessageresult-harmonyos-0000002392643525
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 发送与接收RTM消息"
updated: "2026-10-26 08:59:41"
---
# PublishRtmChannelMessageResult

| Interface Info |
| --- |
| export interface PublishRtmChannelMessageResult extends [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/errorresult-harmonyos-0000002392643577) 发布RTM频道消息回调结果对象。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| channelId | string | 频道ID。 |
| clientMsgId | string | 客户端发送消息唯一标识。 |
| serverMsgId | string | 全局发送消息唯一标识。 |
| code | number | 返回码。 |
| msg | string | 返回信息。 |
