---
title: "GetRtmChannelHistoryMessagesResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesresult-harmonyos-0000002392723441
fileName: getrtmchannelhistorymessagesresult-harmonyos-0000002392723441
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 查询频道历史消息"
updated: "2026-10-26 08:59:41"
---
# GetRtmChannelHistoryMessagesResult

| Interface Info |
| --- |
| export interface GetRtmChannelHistoryMessagesResult extends [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/errorresult-harmonyos-0000002392643577) 查询RTM频道历史消息回调结果对象。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| channelId | string | 频道ID。 |
| channelMessages | Array<[RtmChannelHistoryMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelhistorymessage-harmonyos-0000002358963572)> | 频道历史消息。 |
| code | number | 返回码。 |
| msg | string | 返回信息。 |
