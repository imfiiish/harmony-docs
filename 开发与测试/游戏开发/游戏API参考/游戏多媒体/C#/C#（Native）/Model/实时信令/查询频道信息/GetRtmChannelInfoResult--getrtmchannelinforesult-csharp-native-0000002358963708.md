---
title: "GetRtmChannelInfoResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforesult-csharp-native-0000002358963708
fileName: getrtmchannelinforesult-csharp-native-0000002358963708
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > C# > C#（Native） > Model > 实时信令 > 查询频道信息"
updated: "2026-10-26 08:59:42"
---
# GetRtmChannelInfoResult

| Class Info |
| --- |
| public class GetRtmChannelInfoResult : [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-errorresult-csharp-native-0000002392723637) 查询RTM频道信息结果。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChannelId | string | 频道ID。 |
| MemberCount | int | 频道内已订阅玩家数量。 |
| MemberInfos | List<[RtmChannelMemberInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelmemberinfo-csharp-native-0000002359123656)> | 频道内玩家列表。 |
| Code | int | 返回码。 |
| Msg | string | 描述信息。 |
