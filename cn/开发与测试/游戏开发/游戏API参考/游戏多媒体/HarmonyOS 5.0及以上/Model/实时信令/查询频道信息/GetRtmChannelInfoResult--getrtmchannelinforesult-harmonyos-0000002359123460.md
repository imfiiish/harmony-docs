---
title: "GetRtmChannelInfoResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-harmonyos-0000002359123460
fileName: getrtmchannelinforesult-harmonyos-0000002359123460
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 查询频道信息"
updated: "2026-10-26 08:59:41"
---
# GetRtmChannelInfoResult

| Interface Info |
| --- |
| export interface GetRtmChannelInfoResult extends [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/errorresult-harmonyos-0000002392643577) 查询RTM频道信息回调结果对象。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| channelId | string | 频道ID。 |
| memberCount | number | 频道人数。 |
| memberInfos | Array<[RtmChannelMemberInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelmemberinfo-harmonyos-0000002358963576)> | 玩家信息。 |
| code | number | 返回码。 |
| msg | string | 返回信息。 |
