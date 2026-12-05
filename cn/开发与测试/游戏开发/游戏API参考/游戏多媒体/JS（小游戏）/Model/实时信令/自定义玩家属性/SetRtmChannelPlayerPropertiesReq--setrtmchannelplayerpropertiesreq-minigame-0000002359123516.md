---
title: "SetRtmChannelPlayerPropertiesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/setrtmchannelplayerpropertiesreq-minigame-0000002359123516
fileName: setrtmchannelplayerpropertiesreq-minigame-0000002359123516
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏） > Model > 实时信令 > 自定义玩家属性"
updated: "2026-10-26 08:59:41"
---
# SetRtmChannelPlayerPropertiesReq

| Interface Info |
| --- |
| export interface SetRtmChannelPlayerPropertiesReq 设置RTM频道内玩家自定义属性请求对象。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| channelId | string | Mandatory | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| playerProperties | {[k: string]: string} | Mandatory | 玩家自定义属性。属性Key最长100个字节，属性value最长1948个字节。最多可设置5组。 |
