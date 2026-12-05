---
title: "GetRtmChannelInfoReq"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/getrtmchannelinforeq-harmonyos-0000002392643561
fileName: getrtmchannelinforeq-harmonyos-0000002392643561
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 查询频道信息"
updated: "2026-10-26 08:59:41"
---
# GetRtmChannelInfoReq

| Interface Info |
| --- |
| export interface GetRtmChannelInfoReq 查询RTM频道信息请求对象。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| channelId | string | Mandatory | 频道ID，仅支持数字(0-9)和字母 (A-Z,a-z)。 |
| isReturnMembers | boolean | Optional | 是否返回频道成员。 true：返回false：不返回 默认为false。 |
