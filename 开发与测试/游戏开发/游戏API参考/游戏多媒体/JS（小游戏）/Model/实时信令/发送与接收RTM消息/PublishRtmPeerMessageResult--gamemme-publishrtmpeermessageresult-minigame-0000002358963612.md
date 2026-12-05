---
title: "PublishRtmPeerMessageResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-publishrtmpeermessageresult-minigame-0000002358963612
fileName: gamemme-publishrtmpeermessageresult-minigame-0000002358963612
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏） > Model > 实时信令 > 发送与接收RTM消息"
updated: "2026-10-26 08:59:41"
---
# PublishRtmPeerMessageResult

| Interface Info |
| --- |
| export interface PublishRtmPeerMessageResult extends [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652) 发送RTM点对点消息回调结果对象。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| peerId | string | 消息接收方的玩家ID。 |
| clientMsgId | string | 客户端发送消息唯一标识。 |
| serverMsgId | string | 全局发送消息唯一标识。 |
| code | number | 返回码。 |
| msg | string | 返回信息。 |
