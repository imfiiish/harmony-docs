---
title: "GetRtmChannelPlayerPropertiesReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelplayerpropertiesreq-minigame-0000002358963620
fileName: getrtmchannelplayerpropertiesreq-minigame-0000002358963620
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > JS（小游戏） > Model > 实时信令 > 自定义玩家属性"
updated: "2026-10-26 08:59:41"
---
# GetRtmChannelPlayerPropertiesReq

| Interface Info |
| --- |
| export interface GetRtmChannelPlayerPropertiesReq 查询RTM频道内玩家自定义属性请求对象。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| channelId | string | Mandatory | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| openIds | Array<string> | Mandatory | 玩家ID集合。最多支持100人。 |
