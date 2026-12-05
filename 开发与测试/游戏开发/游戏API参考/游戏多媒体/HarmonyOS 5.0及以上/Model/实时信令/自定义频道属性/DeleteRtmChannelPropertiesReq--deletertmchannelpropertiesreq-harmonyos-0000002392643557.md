---
title: "DeleteRtmChannelPropertiesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/deletertmchannelpropertiesreq-harmonyos-0000002392643557
fileName: deletertmchannelpropertiesreq-harmonyos-0000002392643557
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 自定义频道属性"
updated: "2026-10-26 08:59:42"
---
# DeleteRtmChannelPropertiesReq

| Interface Info |
| --- |
| export interface DeleteRtmChannelPropertiesReq 删除RTM频道自定义属性请求对象。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| channelId | string | Mandatory | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| keys | Array<string> | Mandatory | 频道自定义属性key集合，最多5条。 |
