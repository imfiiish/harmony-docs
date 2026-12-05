---
title: "RtmChannelMemberInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/rtmchannelmemberinfo-harmonyos-0000002358963576
fileName: rtmchannelmemberinfo-harmonyos-0000002358963576
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 游戏多媒体 > HarmonyOS 5.0及以上 > Model > 实时信令 > 公共"
updated: "2026-10-26 08:59:41"
---
# RtmChannelMemberInfo

| Interface Info |
| --- |
| export interface RtmChannelMemberInfo RTM频道内成员信息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| openId | string | 玩家ID。 |
| status | number | RTM连接状态。 0：未连接1：已连接 |
| playerProperties | {[k: string]: string} | 玩家自定义属性。 |
