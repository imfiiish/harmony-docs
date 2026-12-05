---
title: "GetRtmChannelPropertiesResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelpropertiesresult-harmonyos-0000002358963556
fileName: getrtmchannelpropertiesresult-harmonyos-0000002358963556
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 自定义频道属性"
updated: "2026-10-26 08:59:42"
---
# GetRtmChannelPropertiesResult

| Interface Info |
| --- |
| export interface GetRtmChannelPropertiesResult extends [ErrorResult](https://developer.huawei.com/consumer/cn/doc/doccenter-games/errorresult-harmonyos-0000002392643577) 查询RTM频道自定义属性回调结果对象。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| channelId | string | 频道ID。 |
| channelProperties | {[k: string]: string} | 频道自定义属性。 |
| code | number | 返回码。 |
| msg | string | 返回信息。 |
