---
title: "SetRtmChannelPropertiesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelpropertiesreq-harmonyos-0000002392643549
fileName: setrtmchannelpropertiesreq-harmonyos-0000002392643549
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 自定义频道属性"
updated: "2026-10-26 08:59:41"
---
# SetRtmChannelPropertiesReq

| Interface Info |
| --- |
| export interface SetRtmChannelPropertiesReq 设置RTM频道自定义属性请求对象。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| channelId | string | Mandatory | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| channelProperties | {[k: string]: string} | Mandatory | 频道自定义属性。属性key最长100个字节，属性value最长1948个字节。最多可设置5组。 |
