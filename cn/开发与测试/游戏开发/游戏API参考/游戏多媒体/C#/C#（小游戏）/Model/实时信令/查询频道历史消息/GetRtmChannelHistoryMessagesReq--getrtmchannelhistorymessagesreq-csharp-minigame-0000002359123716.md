---
title: "GetRtmChannelHistoryMessagesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelhistorymessagesreq-csharp-minigame-0000002359123716
fileName: getrtmchannelhistorymessagesreq-csharp-minigame-0000002359123716
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（小游戏） > Model > 实时信令 > 查询频道历史消息"
updated: "2026-10-26 08:59:42"
---
# GetRtmChannelHistoryMessagesReq

| Class Info |
| --- |
| public class GetRtmChannelHistoryMessagesReq 查询RTM频道历史消息请求。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChannelId | string | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| StartTime | long | 查询消息的开始时间，大于等于0，单位：毫秒。不传或传0即查询所有时间范围。 |
| Count | int | 查询消息数量，大于等于0。不传或传0即查询频道内所有消息。 |
