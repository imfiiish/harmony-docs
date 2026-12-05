---
title: "PublishRtmPeerMessageReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessagereq-harmonyos-0000002359123424
fileName: gamemme-publishrtmpeermessagereq-harmonyos-0000002359123424
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 发送与接收RTM消息"
updated: "2026-10-26 08:59:41"
---
# PublishRtmPeerMessageReq

| Interface Info |
| --- |
| export interface PublishRtmPeerMessageReq extends [RtmMessageContent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmmessagecontent-harmonyos-0000002392723445) 发送RTM点对点消息请求对象。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| peerId | string | Mandatory | 消息接收方的玩家ID。 |
| messageType | number | Mandatory | 消息类型。 1：文本2：二进制 |
| message | string/Uint8Array | Mandatory | 消息内容。 说明： 当消息类型为文本时，消息内容最长为1KB。当消息类型为二进制时，消息内容最长为32KB。 |
