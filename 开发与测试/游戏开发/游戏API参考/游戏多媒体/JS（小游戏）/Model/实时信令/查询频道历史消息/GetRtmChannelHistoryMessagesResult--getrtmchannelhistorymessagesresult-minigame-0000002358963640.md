---
title: "GetRtmChannelHistoryMessagesResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesresult-minigame-0000002358963640
fileName: getrtmchannelhistorymessagesresult-minigame-0000002358963640
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏） > Model > 实时信令 > 查询频道历史消息"
updated: "2026-10-26 08:59:41"
---
# GetRtmChannelHistoryMessagesResult

| Interface Info |
| --- |
| export interface GetRtmChannelHistoryMessagesResult extends [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652) 查询RTM频道历史消息回调结果对象。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| channelId | string | 频道ID。 |
| channelMessages | Array<[RtmChannelHistoryMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelhistorymessage-minigame-0000002392643653)> | 频道历史消息。 |
| code | number | 返回码。 |
| msg | string | 返回信息。 |
