---
title: "MatchGroupConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchgroupconfig-js-0000002361675952
fileName: gameobe-matchgroupconfig-js-0000002361675952
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 对象定义 > 客户端对象 > 匹配配置"
updated: "2026-10-26 08:59:41"
---
# MatchGroupConfig

| Interface Info |
| --- |
| export interface MatchGroupConfig 组队匹配参数配置。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| playerInfos | [MatchPlayerInfoParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchplayerinfoparam-js-0000002361516072)[] | Mandatory | 包含匹配规则的玩家信息列表。 |
| teamInfo | [MatchTeamInfoParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchteaminfoparam-js-0000002395196013) | Optional | 包含匹配规则的队伍信息。 说明： 非对称匹配场景必填，用于存放队伍编号值。 对称匹配时，传null或者不填。 |
| matchCode | string | Mandatory | 匹配规则编号。 说明： 可前往[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，获取匹配规则列表中对应的[规则code](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-ruleconfiguration-0000002361670428#ZH-CN_TOPIC_0000002361670428__p207025895713)。 |
