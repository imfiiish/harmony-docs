---
title: "GetRtmChannelHistoryMessagesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-harmonyos-0000002359123464
fileName: getrtmchannelhistorymessagesreq-harmonyos-0000002359123464
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 查询频道历史消息"
updated: "2026-10-26 08:59:41"
---
# GetRtmChannelHistoryMessagesReq

| Interface Info |
| --- |
| export interface GetRtmChannelHistoryMessagesReq 查询RTM频道历史消息请求对象。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| channelId | string | Mandatory | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| startTime | number | Optional | 查询消息的开始时间戳，大于等于0，单位：毫秒。不传或传0即查询所有时间范围。 |
| count | number | Optional | 查询消息数量，大于等于0，单位：条，不传或传0即查询频道内所有消息。 |
