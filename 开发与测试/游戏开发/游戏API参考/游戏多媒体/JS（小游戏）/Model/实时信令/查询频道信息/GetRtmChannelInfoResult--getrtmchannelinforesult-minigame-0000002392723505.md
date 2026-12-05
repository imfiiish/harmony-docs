---
title: "GetRtmChannelInfoResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-minigame-0000002392723505
fileName: getrtmchannelinforesult-minigame-0000002392723505
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏） > Model > 实时信令 > 查询频道信息"
updated: "2026-10-26 08:59:41"
---
# GetRtmChannelInfoResult

| Interface Info |
| --- |
| export interface GetRtmChannelInfoResult extends [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-minigame-0000002358963652) 查询RTM频道信息回调结果对象。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| channelId | string | 频道ID。 |
| memberCount | number | 频道人数。 |
| memberInfos | Array<[RtmChannelMemberInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelmemberinfo-minigame-0000002392643657)> | 玩家信息。 |
| code | number | 返回码。 |
| msg | string | 返回信息。 |
