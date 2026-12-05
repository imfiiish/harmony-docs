---
title: "GetRtmChannelPlayerPropertiesResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesresult-harmonyos-0000002358963544
fileName: getrtmchannelplayerpropertiesresult-harmonyos-0000002358963544
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 自定义玩家属性"
updated: "2026-10-26 08:59:41"
---
# GetRtmChannelPlayerPropertiesResult

| Interface Info |
| --- |
| export interface GetRtmChannelPlayerPropertiesResult extends [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/errorresult-harmonyos-0000002392643577) 查询RTM频道内玩家自定义属性回调结果对象。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| channelId | string | 频道ID。 |
| memberInfos | Array<[RtmChannelMemberInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelmemberinfo-harmonyos-0000002358963576)> | RTM频道内玩家信息。最多100条。 |
| code | number | 返回码。 |
| msg | string | 返回信息。 |
