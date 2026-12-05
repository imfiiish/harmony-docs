---
title: "MatchPlayerConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchplayerconfig-csharp-0000002395196085
fileName: gameobe-matchplayerconfig-csharp-0000002395196085
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > C# SDK > 对象定义 > 客户端对象 > 匹配配置"
updated: "2026-10-26 08:59:41"
---
# MatchPlayerConfig

| Class Info |
| --- |
| namespace Com.Huawei.Game.Gobes public class MatchPlayerConfig 在线匹配参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| MatchCode | string | Mandatory | 匹配规则编号。 说明： 可前往[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，获取匹配规则列表中对应的[规则code](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-ruleconfiguration-0000002361670428#ZH-CN_TOPIC_0000002361670428__p207025895713)。 |
| PlayerInfo | [MatchPlayerInfoParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchplayerinfoparam-csharp-0000002361676032) | Mandatory | 在线匹配玩家信息。 |
| TeamInfo | [MatchTeamInfoParam](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-matchteaminfoparam-csharp-0000002395355989) | Optional | 在线匹配队伍信息。 说明： 非对称匹配场景必填，用于存放队伍编号值。 对称匹配时，传null或者不填。 |
